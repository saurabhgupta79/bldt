"""
AMD Battery Life Diagnostic Tool - Flask Backend Server
Provides REST API and WebSocket interface for the diagnostic tool
"""

import json
import time
from pathlib import Path
from flask import Flask, request, jsonify, send_file, send_from_directory
from flask_cors import CORS
from flask_socketio import SocketIO, emit
import threading
from datetime import datetime

# Import our backend modules
import sys
sys.path.insert(0, str(Path(__file__).parent))

from backend.system_info import AMDSystemCollector
from backend.power_metrics import AMDPowerCollector
from backend.test_orchestrator import TestOrchestrator, TestConfig
from backend.report_generator import ReportGenerator
import config


# Initialize Flask app
app = Flask(__name__, static_folder='frontend', static_url_path='')
app.config['SECRET_KEY'] = 'amd-battery-diagnostic-secret-key'
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Initialize components
system_collector = AMDSystemCollector()
test_orchestrator = TestOrchestrator(config.DATA_DIR, config.REPORTS_DIR)
report_generator = ReportGenerator(config.REPORTS_DIR)

# Active test tracking
active_tests = {}


@app.route('/')
def index():
    """Serve the main application"""
    try:
        return send_from_directory('frontend', 'index.html')
    except Exception as e:
        # Fallback if frontend directory doesn't exist
        return f"""
        <html>
        <head><title>AMD Battery Tool</title></head>
        <body style="font-family: Arial; padding: 40px; text-align: center;">
            <h1 style="color: #ED1C24;">AMD Battery Life Diagnostic Tool</h1>
            <p>Frontend not found. Please ensure frontend/index.html exists.</p>
            <p>Error: {str(e)}</p>
            <p>API is running at: <a href="/api/system-info">/api/system-info</a></p>
        </body>
        </html>
        """, 200


@app.route('/api/system-info', methods=['GET'])
def get_system_info():
    """Get current system information"""
    try:
        system_info = system_collector.get_system_info()
        return jsonify({
            'success': True,
            'data': {
                'hostname': system_info.hostname,
                'os_name': system_info.os_name,
                'os_version': system_info.os_version,
                'cpu': {
                    'brand': system_info.cpu.brand,
                    'model': system_info.cpu.model,
                    'architecture': system_info.cpu.architecture,
                    'cores': system_info.cpu.cores,
                    'threads': system_info.cpu.threads,
                    'base_frequency': system_info.cpu.base_frequency,
                    'max_frequency': system_info.cpu.max_frequency
                },
                'battery': system_info.battery_info,
                'manufacturer': system_info.manufacturer,
                'model': system_info.model
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/battery-status', methods=['GET'])
def get_battery_status():
    """Get current battery status"""
    try:
        battery_info = system_collector.get_battery_info()
        return jsonify({
            'success': True,
            'data': battery_info
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/tests/available', methods=['GET'])
def get_available_tests():
    """Get list of available tests"""
    return jsonify({
        'success': True,
        'data': config.TEST_TYPES
    })


@app.route('/api/tests/start', methods=['POST'])
def start_test():
    """Start a diagnostic test"""
    try:
        data = request.json
        
        # Create test configuration
        test_config = TestConfig(
            test_type=data.get('test_type'),
            power_source=data.get('power_source', 'DC'),
            min_battery_charge=data.get('min_battery_charge', 90),
            duration=data.get('duration', 600),
            delay=data.get('delay', 0),
            sampling_interval=data.get('sampling_interval', 1.0),
            collect_debug_info=data.get('collect_debug_info', False),
            group_by_process=data.get('group_by_process', False)
        )
        
        # Create progress callback
        def progress_callback(percent, message):
            socketio.emit('test_progress', {
                'test_id': test_id,
                'percent': percent,
                'message': message
            })
        
        # Generate test ID
        test_id = f"{test_config.test_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        # Run test in background thread
        def run_test_thread():
            try:
                result = test_orchestrator.run_test(test_config, progress_callback)
                
                # Generate report
                if result.status == "completed":
                    with open(result.data_path, 'r') as f:
                        test_data = json.load(f)
                    
                    report_path = report_generator.generate_report(test_data)
                    result.report_path = report_path
                    
                    # Save updated result
                    with open(result.data_path, 'w') as f:
                        json.dump(result.__dict__, f, indent=2, default=str)
                
                # Notify completion
                socketio.emit('test_complete', {
                    'test_id': test_id,
                    'status': result.status,
                    'report_path': result.report_path,
                    'error': result.error
                })
                
                # Remove from active tests
                if test_id in active_tests:
                    del active_tests[test_id]
                    
            except Exception as e:
                socketio.emit('test_error', {
                    'test_id': test_id,
                    'error': str(e)
                })
        
        # Start test thread
        thread = threading.Thread(target=run_test_thread, daemon=True)
        thread.start()
        
        active_tests[test_id] = {
            'config': test_config,
            'thread': thread,
            'start_time': time.time()
        }
        
        return jsonify({
            'success': True,
            'test_id': test_id,
            'message': 'Test started successfully'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/tests/status/<test_id>', methods=['GET'])
def get_test_status(test_id):
    """Get status of a running test"""
    if test_id in active_tests:
        test_info = active_tests[test_id]
        return jsonify({
            'success': True,
            'status': 'running',
            'elapsed_time': time.time() - test_info['start_time']
        })
    else:
        return jsonify({
            'success': True,
            'status': 'not_found'
        })


@app.route('/api/reports', methods=['GET'])
def get_reports():
    """Get list of all generated reports"""
    try:
        reports = []
        
        # Scan data directory for test results
        for data_file in config.DATA_DIR.glob('*_data.json'):
            try:
                with open(data_file, 'r') as f:
                    result = json.load(f)
                
                # Find corresponding report
                report_file = config.REPORTS_DIR / data_file.name.replace('_data.json', '_report.html')
                
                reports.append({
                    'test_id': result.get('test_id'),
                    'test_type': result.get('test_type'),
                    'status': result.get('status'),
                    'start_time': result.get('start_time'),
                    'duration': result.get('duration'),
                    'report_exists': report_file.exists(),
                    'report_path': str(report_file) if report_file.exists() else None,
                    'data_path': str(data_file),
                    'size_mb': data_file.stat().st_size / (1024 * 1024)
                })
            except Exception as e:
                print(f"Error loading report {data_file}: {e}")
                continue
        
        # Sort by start time (most recent first)
        reports.sort(key=lambda x: x['start_time'], reverse=True)
        
        return jsonify({
            'success': True,
            'data': reports
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/reports/<test_id>/view', methods=['GET'])
def view_report(test_id):
    """View a generated report"""
    try:
        report_file = config.REPORTS_DIR / f"{test_id}_report.html"
        
        if not report_file.exists():
            return jsonify({'success': False, 'error': 'Report not found'}), 404
        
        return send_file(report_file, mimetype='text/html')
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/reports/<test_id>/download', methods=['GET'])
def download_report(test_id):
    """Download report data as ZIP"""
    try:
        data_file = config.DATA_DIR / f"{test_id}_data.json"
        
        if not data_file.exists():
            return jsonify({'success': False, 'error': 'Data file not found'}), 404
        
        return send_file(data_file, as_attachment=True, download_name=f"{test_id}_data.json")
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/reports/<test_id>/delete', methods=['DELETE'])
def delete_report(test_id):
    """Delete a report and its data"""
    try:
        deleted = []
        
        # Delete data file
        data_file = config.DATA_DIR / f"{test_id}_data.json"
        if data_file.exists():
            data_file.unlink()
            deleted.append('data')
        
        # Delete report file
        report_file = config.REPORTS_DIR / f"{test_id}_report.html"
        if report_file.exists():
            report_file.unlink()
            deleted.append('report')
        
        return jsonify({
            'success': True,
            'deleted': deleted
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/reports/<test_id>/regenerate', methods=['POST'])
def regenerate_report(test_id):
    """Regenerate report with different parameters"""
    try:
        data_file = config.DATA_DIR / f"{test_id}_data.json"
        
        if not data_file.exists():
            return jsonify({'success': False, 'error': 'Data file not found'}), 404
        
        # Load test data
        with open(data_file, 'r') as f:
            test_data = json.load(f)
        
        # Regenerate report
        report_path = report_generator.generate_report(test_data)
        
        return jsonify({
            'success': True,
            'report_path': report_path
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/power/current', methods=['GET'])
def get_current_power():
    """Get current power metrics"""
    try:
        # Quick power sample
        power_collector = AMDPowerCollector(sampling_interval=0.1)
        power_collector.start_collection()
        time.sleep(1)
        power_collector.stop_collection()
        
        summary = power_collector.get_summary()
        
        return jsonify({
            'success': True,
            'data': summary
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# WebSocket events
@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    emit('connected', {'message': 'Connected to AMD Battery Diagnostic Tool'})


@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    print('Client disconnected')


@socketio.on('subscribe_power')
def handle_power_subscription():
    """Subscribe to real-time power updates"""
    def send_power_updates():
        power_collector = AMDPowerCollector(sampling_interval=1.0)
        power_collector.start_collection()
        
        while True:
            time.sleep(2)
            if len(power_collector.samples) > 0:
                latest = power_collector.samples[-1]
                emit('power_update', {
                    'cpu_percent': latest.cpu_percent,
                    'cpu_freq': latest.cpu_freq,
                    'power_watts': latest.power_watts,
                    'battery_percent': latest.battery_percent,
                    'c_state': latest.c_state,
                    'temperature': latest.temperature
                })
    
    thread = threading.Thread(target=send_power_updates, daemon=True)
    thread.start()


# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'success': False, 'error': 'Resource not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({'success': False, 'error': 'Internal server error'}), 500


if __name__ == '__main__':
    print(f"""
    ╔═══════════════════════════════════════════════════════╗
    ║   AMD Battery Life Diagnostic Tool - Server          ║
    ║   Version {config.APP_VERSION}                                  ║
    ╚═══════════════════════════════════════════════════════╝
    
    Server starting on http://{config.HOST}:{config.PORT}
    
    Press Ctrl+C to stop
    """)
    
    # Create necessary directories
    for directory in [config.DATA_DIR, config.REPORTS_DIR, config.LOGS_DIR]:
        directory.mkdir(exist_ok=True)
    
    # Start server
    socketio.run(app, host=config.HOST, port=config.PORT, debug=config.DEBUG)
