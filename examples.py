"""
AMD Battery Life Diagnostic Tool - Usage Examples
This file demonstrates how to use the tool programmatically
"""

import time
import json
from pathlib import Path
from backend.system_info import AMDSystemCollector
from backend.power_metrics import AMDPowerCollector
from backend.test_orchestrator import TestOrchestrator, TestConfig
from backend.report_generator import ReportGenerator


def example_1_system_info():
    """Example 1: Get system information"""
    print("\n" + "="*60)
    print("Example 1: System Information Collection")
    print("="*60)
    
    collector = AMDSystemCollector()
    system_info = collector.get_system_info()
    
    print(f"\nHostname: {system_info.hostname}")
    print(f"CPU: {system_info.cpu.brand} {system_info.cpu.model}")
    print(f"Architecture: {system_info.cpu.architecture}")
    print(f"Cores: {system_info.cpu.cores} / Threads: {system_info.cpu.threads}")
    print(f"Base Frequency: {system_info.cpu.base_frequency:.2f} GHz")
    print(f"Max Frequency: {system_info.cpu.max_frequency:.2f} GHz")
    print(f"Features: {', '.join(system_info.cpu.features[:3])}...")
    
    if system_info.battery_info.get('present'):
        print(f"\nBattery: {system_info.battery_info['percent']}%")
        print(f"Status: {system_info.battery_info['status']}")


def example_2_power_monitoring():
    """Example 2: Real-time power monitoring"""
    print("\n" + "="*60)
    print("Example 2: Real-Time Power Monitoring (10 seconds)")
    print("="*60)
    
    collector = AMDPowerCollector(sampling_interval=1.0)
    
    print("\nStarting collection...")
    collector.start_collection()
    
    # Monitor for 10 seconds
    for i in range(10):
        time.sleep(1)
        if len(collector.samples) > 0:
            latest = collector.samples[-1]
            print(f"[{i+1}s] CPU: {latest.cpu_percent:5.1f}% | "
                  f"Freq: {latest.cpu_freq:6.0f} MHz | "
                  f"Power: {latest.power_watts:5.2f} W | "
                  f"State: {latest.c_state}")
    
    collector.stop_collection()
    
    # Show statistics
    stats = collector.get_power_statistics()
    print(f"\nStatistics:")
    print(f"  Average Power: {stats['avg_watts']:.2f} W")
    print(f"  Min Power: {stats['min_watts']:.2f} W")
    print(f"  Max Power: {stats['max_watts']:.2f} W")
    
    # Show C-State distribution
    c_states = collector.get_c_state_distribution()
    print(f"\nC-State Distribution:")
    for state, percent in c_states.items():
        print(f"  {state}: {percent:.1f}%")


def example_3_process_analysis():
    """Example 3: Process power analysis"""
    print("\n" + "="*60)
    print("Example 3: Process Power Analysis")
    print("="*60)
    
    collector = AMDPowerCollector(sampling_interval=1.0)
    collector.start_collection()
    
    print("\nCollecting data for 5 seconds...")
    time.sleep(5)
    
    collector.stop_collection()
    
    # Get top processes
    processes = collector.get_process_power_info()
    
    print(f"\nTop 10 Power-Consuming Processes:")
    print(f"{'Process':<30} {'CPU %':>8} {'Power (mW)':>12} {'Memory (MB)':>12}")
    print("-" * 65)
    
    for proc in processes[:10]:
        print(f"{proc.name:<30} {proc.cpu_percent:>7.1f}% "
              f"{proc.power_estimate_mw:>11.0f} {proc.memory_mb:>11.1f}")


def example_4_battery_assessment():
    """Example 4: Quick battery assessment"""
    print("\n" + "="*60)
    print("Example 4: Battery Assessment (15 seconds)")
    print("="*60)
    
    collector = AMDPowerCollector(sampling_interval=1.0)
    
    print("\nStarting battery assessment...")
    collector.start_collection()
    
    time.sleep(15)
    
    collector.stop_collection()
    
    # Get battery statistics
    battery_stats = collector.get_battery_statistics()
    
    if battery_stats:
        print(f"\nBattery Assessment Results:")
        print(f"  Start Level: {battery_stats['start_percent']:.1f}%")
        print(f"  End Level: {battery_stats['end_percent']:.1f}%")
        print(f"  Drain: {battery_stats['drain_percent']:.2f}%")
        print(f"  Drain Rate: {battery_stats['drain_rate_percent_per_hour']:.2f}% / hour")
        
        if battery_stats.get('estimated_life_hours'):
            hours = battery_stats['estimated_life_hours']
            minutes = battery_stats['estimated_life_minutes']
            print(f"\n  Estimated Battery Life: {hours:.1f} hours ({minutes:.0f} minutes)")
    else:
        print("\nNo battery detected or insufficient data")


def example_5_run_full_test():
    """Example 5: Run a full diagnostic test"""
    print("\n" + "="*60)
    print("Example 5: Running Full Diagnostic Test")
    print("="*60)
    
    # Setup
    data_dir = Path("./data")
    reports_dir = Path("./reports")
    data_dir.mkdir(exist_ok=True)
    reports_dir.mkdir(exist_ok=True)
    
    orchestrator = TestOrchestrator(data_dir, reports_dir)
    
    # Configure test
    config = TestConfig(
        test_type="config-checker",
        duration=10,  # Short test for demo
        power_source="AC"
    )
    
    def progress_callback(percent, message):
        print(f"[{percent:3d}%] {message}")
    
    print("\nRunning System Configuration Checker...")
    result = orchestrator.run_test(config, progress_callback)
    
    print(f"\nTest Results:")
    print(f"  Status: {result.status}")
    print(f"  Duration: {result.duration:.1f} seconds")
    
    if result.status == "completed":
        print(f"  Data saved to: {result.data_path}")
        
        # Generate report
        report_generator = ReportGenerator(reports_dir)
        with open(result.data_path, 'r') as f:
            test_data = json.load(f)
        
        report_path = report_generator.generate_report(test_data)
        print(f"  Report saved to: {report_path}")
    elif result.error:
        print(f"  Error: {result.error}")


def example_6_api_client():
    """Example 6: Using the REST API"""
    print("\n" + "="*60)
    print("Example 6: REST API Client Example")
    print("="*60)
    
    print("\nNOTE: This example requires the server to be running")
    print("Start the server with: python app.py")
    print("\nAPI Examples:")
    
    examples = [
        ("Get system info", "GET", "http://localhost:5000/api/system-info"),
        ("Get battery status", "GET", "http://localhost:5000/api/battery-status"),
        ("List reports", "GET", "http://localhost:5000/api/reports"),
        ("Start test", "POST", "http://localhost:5000/api/tests/start"),
    ]
    
    for name, method, url in examples:
        print(f"\n{name}:")
        print(f"  {method} {url}")
    
    print("\nFor actual usage, use requests library:")
    print("""
    import requests
    
    # Get system info
    response = requests.get('http://localhost:5000/api/system-info')
    data = response.json()
    print(data)
    
    # Start a test
    response = requests.post('http://localhost:5000/api/tests/start', json={
        'test_type': 'battery-assessment',
        'duration': 600,
        'min_battery_charge': 90
    })
    test_id = response.json()['test_id']
    """)


def example_7_export_data():
    """Example 7: Export collected data"""
    print("\n" + "="*60)
    print("Example 7: Data Export")
    print("="*60)
    
    collector = AMDPowerCollector(sampling_interval=1.0)
    
    print("\nCollecting data for export...")
    collector.start_collection()
    time.sleep(5)
    collector.stop_collection()
    
    # Export to JSON
    export_path = Path("./temp/power_data_export.json")
    export_path.parent.mkdir(exist_ok=True)
    
    collector.export_samples(str(export_path))
    
    print(f"\nData exported to: {export_path}")
    print(f"File size: {export_path.stat().st_size / 1024:.1f} KB")
    
    # Show summary
    summary = collector.get_summary()
    print(f"\nExported data contains:")
    print(f"  Samples: {summary['sample_count']}")
    print(f"  Duration: {summary['duration_seconds']:.1f} seconds")
    print(f"  Top processes: {len(summary['top_processes'])}")


def main():
    """Run all examples"""
    print("\n" + "="*70)
    print(" " * 10 + "AMD Battery Life Diagnostic Tool - Usage Examples")
    print("="*70)
    
    try:
        # Run examples
        example_1_system_info()
        time.sleep(1)
        
        example_2_power_monitoring()
        time.sleep(1)
        
        example_3_process_analysis()
        time.sleep(1)
        
        example_4_battery_assessment()
        time.sleep(1)
        
        example_5_run_full_test()
        time.sleep(1)
        
        example_6_api_client()
        time.sleep(1)
        
        example_7_export_data()
        
        print("\n" + "="*70)
        print("All examples completed successfully!")
        print("="*70 + "\n")
        
    except KeyboardInterrupt:
        print("\n\nExamples interrupted by user")
    except Exception as e:
        print(f"\n\nError running examples: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
