# AMD Battery Life Diagnostic Tool - Complete Documentation

## Table of Contents
1. [Quick Start](#quick-start)
2. [Architecture Overview](#architecture-overview)
3. [File Structure](#file-structure)
4. [Backend Components](#backend-components)
5. [API Reference](#api-reference)
6. [Test Types Deep Dive](#test-types-deep-dive)
7. [AMD-Specific Features](#amd-specific-features)
8. [Report Format](#report-format)
9. [Customization Guide](#customization-guide)
10. [Troubleshooting](#troubleshooting)

---

## Quick Start

### Installation
```bash
# Extract the package
tar -xzf amd_battery_tool.tar.gz
cd amd_battery_tool

# Run quick start (Windows)
start.bat

# Or manual start
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### First Test
1. Open browser to `http://localhost:5000`
2. Click "System Configuration Checker"
3. Review prerequisites (green checkmarks required)
4. Click "START TEST"
5. Wait for completion (~5 minutes)
6. View auto-generated report

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                    Web Browser (UI)                      │
│              React/HTML + WebSocket Client               │
└────────────┬────────────────────────────────────────────┘
             │ HTTP/WS
             ▼
┌─────────────────────────────────────────────────────────┐
│              Flask Application Server                     │
│         REST API + WebSocket Server (app.py)             │
└────────┬───────────────────────┬────────────────────────┘
         │                       │
         ▼                       ▼
┌──────────────────┐   ┌──────────────────────┐
│ Test Orchestrator│   │   Report Generator   │
│  (Manages Tests) │   │  (HTML/PDF Reports)  │
└────────┬─────────┘   └──────────────────────┘
         │
         ├──────────┬──────────┬───────────┐
         ▼          ▼          ▼           ▼
  ┌──────────┐ ┌─────────┐ ┌────────┐ ┌────────┐
  │ System   │ │ Power   │ │Config  │ │Modern  │
  │Info      │ │Metrics  │ │Checker │ │Standby │
  │Collector │ │Collector│ │        │ │        │
  └────┬─────┘ └────┬────┘ └────┬───┘ └────┬───┘
       │            │           │          │
       └────────────┴───────────┴──────────┘
                    │
                    ▼
        ┌──────────────────────────┐
        │  Windows APIs & WMI       │
        │  • Win32_Processor        │
        │  • Win32_Battery          │
        │  • Performance Counters   │
        │  • psutil                 │
        └───────────────────────────┘
```

---

## File Structure

```
amd_battery_tool/
├── app.py                      # Flask server & API
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
├── setup.py                    # Installation script
├── start.bat                   # Windows quick-start
├── README.md                   # Main documentation
├── examples.py                 # Usage examples
│
├── backend/                    # Core backend modules
│   ├── system_info.py         # System detection
│   ├── power_metrics.py       # Power monitoring
│   ├── test_orchestrator.py   # Test management
│   └── report_generator.py    # Report creation
│
├── frontend/                   # Web interface
│   └── index.html             # Main UI
│
├── data/                       # Test data (created at runtime)
├── reports/                    # Generated reports
├── logs/                       # Application logs
└── temp/                       # Temporary files
```

---

## Backend Components

### 1. System Information Collector (`system_info.py`)

**Purpose**: Detects and collects AMD-specific hardware information

**Key Classes**:
- `AMDSystemCollector`: Main collector class
- `CPUInfo`: AMD CPU details dataclass
- `SystemInfo`: Complete system information dataclass

**Features**:
- AMD CPU detection (Ryzen 3/5/7/9, EPYC, Threadripper)
- Architecture identification (Zen, Zen+, Zen 2, Zen 3, Zen 4)
- Feature detection (Precision Boost, Cool'n'Quiet, AMD-V)
- Cache information (L1, L2, L3)
- TDP estimation
- Battery information
- GPU detection (AMD Radeon)

**Usage**:
```python
from backend.system_info import AMDSystemCollector

collector = AMDSystemCollector()
system_info = collector.get_system_info()
print(f"CPU: {system_info.cpu.brand}")
print(f"Architecture: {system_info.cpu.architecture}")
```

### 2. Power Metrics Collector (`power_metrics.py`)

**Purpose**: Real-time power consumption monitoring

**Key Classes**:
- `AMDPowerCollector`: Power data collector
- `PowerSample`: Single power measurement
- `ProcessPowerInfo`: Per-process power data

**Metrics Collected**:
- CPU utilization (total & per-core)
- CPU frequency
- C-State estimation
- Power consumption (watts)
- Battery drain rate
- Temperature
- Process-level power estimates

**Usage**:
```python
from backend.power_metrics import AMDPowerCollector

collector = AMDPowerCollector(sampling_interval=1.0)
collector.start_collection()
# ... wait for collection ...
collector.stop_collection()
stats = collector.get_power_statistics()
```

### 3. Test Orchestrator (`test_orchestrator.py`)

**Purpose**: Manages test execution and workflow

**Key Classes**:
- `TestOrchestrator`: Main test controller
- `TestConfig`: Test configuration
- `TestResult`: Test results dataclass

**Test Flow**:
1. Validate prerequisites
2. Initialize collectors
3. Run test-specific logic
4. Collect and analyze data
5. Generate reports
6. Save results

**Usage**:
```python
from backend.test_orchestrator import TestOrchestrator, TestConfig

orchestrator = TestOrchestrator(data_dir, reports_dir)
config = TestConfig(test_type="battery-assessment", duration=600)
result = orchestrator.run_test(config, progress_callback)
```

### 4. Report Generator (`report_generator.py`)

**Purpose**: Creates HTML reports from test data

**Features**:
- Professional HTML formatting
- AMD branding (colors, styling)
- Interactive charts
- Detailed statistics
- Process analysis tables
- Recommendations section

**Report Sections**:
- Test Summary
- System Information
- Test-Specific Results
- Power Analysis
- Process Analysis
- C-State Distribution
- Recommendations

**Usage**:
```python
from backend.report_generator import ReportGenerator

generator = ReportGenerator(reports_dir)
report_path = generator.generate_report(test_result_data)
```

---

## API Reference

### REST Endpoints

#### GET /api/system-info
Get current system information

**Response**:
```json
{
  "success": true,
  "data": {
    "hostname": "my-pc",
    "cpu": {
      "brand": "AMD Ryzen™ 7",
      "model": "AMD Ryzen 7 7700X",
      "cores": 8,
      "threads": 16
    },
    "battery": {
      "percent": 95,
      "status": "Discharging"
    }
  }
}
```

#### GET /api/battery-status
Get current battery status

**Response**:
```json
{
  "success": true,
  "data": {
    "present": true,
    "percent": 95,
    "status": "Discharging",
    "power_plugged": false,
    "time_remaining": 18000
  }
}
```

#### POST /api/tests/start
Start a new diagnostic test

**Request**:
```json
{
  "test_type": "battery-assessment",
  "duration": 600,
  "min_battery_charge": 90,
  "power_source": "DC",
  "sampling_interval": 1.0
}
```

**Response**:
```json
{
  "success": true,
  "test_id": "battery-assessment_20250213_120000",
  "message": "Test started successfully"
}
```

#### GET /api/reports
List all generated reports

**Response**:
```json
{
  "success": true,
  "data": [
    {
      "test_id": "battery-assessment_20250213_120000",
      "test_type": "battery-assessment",
      "status": "completed",
      "start_time": 1707825600,
      "duration": 650.5,
      "report_path": "./reports/...",
      "size_mb": 2.5
    }
  ]
}
```

### WebSocket Events

#### Client → Server

**subscribe_power**
Subscribe to real-time power updates
```javascript
socket.emit('subscribe_power');
```

#### Server → Client

**connected**
Connection established
```javascript
socket.on('connected', (data) => {
  console.log(data.message);
});
```

**test_progress**
Test progress update (0-100%)
```javascript
socket.on('test_progress', (data) => {
  console.log(data.percent + '% - ' + data.message);
});
```

**power_update**
Real-time power metrics
```javascript
socket.on('power_update', (data) => {
  console.log('CPU:', data.cpu_percent + '%');
  console.log('Power:', data.power_watts + ' W');
});
```

---

## Test Types Deep Dive

### Config Checker Test

**Duration**: ~5 minutes
**Purpose**: Validate system configuration

**Checks Performed**:
1. **Power Plan**: Windows power scheme (Balanced recommended)
2. **AMD Settings**: Precision Boost, Cool'n'Quiet status
3. **PCIe ASPM**: Active State Power Management enabled
4. **USB Suspend**: Selective suspend enabled
5. **Drivers**: All device drivers installed
6. **BIOS**: Version and settings check

**Pass Criteria**:
- All checks return "pass" status
- No missing drivers
- Power settings match recommendations

### Battery Assessment Test

**Duration**: 45-60 minutes (configurable)
**Purpose**: Estimate battery life and analyze consumption

**Data Collected**:
- Battery level (every second)
- CPU usage and frequency
- Power consumption estimate
- Per-process CPU usage
- Temperature readings
- C-State distribution

**Calculations**:
```
Battery Life (hours) = Current Battery % / Drain Rate % per hour
Drain Rate = (Start % - End %) / Test Duration (hours)
Power (watts) = Base Power + (CPU % / 100 * Max Dynamic Power)
```

**Report Includes**:
- Estimated battery life
- Average power consumption
- Top power-consuming processes
- C-State distribution chart
- Recommendations

### Software Hygiene Test

**Duration**: 45-60 minutes (configurable)
**Purpose**: Identify problematic software

**Analysis Performed**:
1. **High Power Processes**: CPU usage > 5%
2. **Context Switching**: Excessive wake-ups
3. **WMI Activity**: Heavy WMI query load
4. **Background Services**: Always-running services
5. **Timer Resolution**: High-frequency timers

**Findings**:
- List of power-hungry applications
- Processes causing excessive wake-ups
- Services that can be disabled
- Optimization recommendations

### Modern Standby Test

**Duration**: 20-30 minutes
**Purpose**: Test sleep performance

**Process**:
1. Record initial battery level
2. Enter Modern Standby (S0)
3. Wait for specified duration
4. Wake system
5. Record final battery level
6. Calculate drain rate

**Metrics**:
- Battery drain during standby (%)
- Drain rate (% per hour)
- Time in low-power state
- Wake sources (if available)

**Ideal Results**:
- < 1% drain per hour during standby
- > 90% time in deepest sleep state

---

## AMD-Specific Features

### CPU Architecture Detection

The tool detects AMD CPU architecture:

```python
Architecture = {
    "7000 series": "Zen 4",    # Ryzen 7950X, 7900X, 7700X, 7600X
    "5000 series": "Zen 3",    # Ryzen 5950X, 5900X, 5800X, 5600X
    "3000 series": "Zen 2",    # Ryzen 3950X, 3900X, 3700X, 3600X
    "2000 series": "Zen+",     # Ryzen 2700X, 2600X
    "1000 series": "Zen"       # Ryzen 1800X, 1700X, 1600X
}
```

### AMD Features Monitored

1. **Precision Boost**: Dynamic frequency scaling
2. **Cool'n'Quiet**: Power-saving technology
3. **Core Performance Boost**: Turbo frequency
4. **AMD-V**: Virtualization support
5. **SVM**: Secure Virtual Machine
6. **Memory Guard**: Memory encryption

### C-State Mapping

AMD C-States monitored:

| State | Name | Description | CPU % Range |
|-------|------|-------------|-------------|
| C0 | Active | CPU executing | > 80% |
| C1 | Auto Halt | Light sleep | 50-80% |
| C2 | Stop Clock | Clock stopped | 20-50% |
| C3 | Sleep | Deeper sleep | 5-20% |
| C6 | Deep Sleep | Deepest sleep | < 5% |

### Power Estimation Model

```
Base Power = 5W (idle system)
Dynamic Power = (CPU % / 100) * TDP
Frequency Factor = Current MHz / Max MHz
Total Power = Base + (Dynamic * Frequency Factor)
```

TDP by CPU Model:
- Ryzen 9 7950X: 170W
- Ryzen 7 7700X: 105W
- Ryzen 5 7600X: 105W
- Mobile Ryzen: 15-45W

---

## Report Format

### HTML Report Structure

```html
<!DOCTYPE html>
<html>
<head>
    <title>AMD Battery Report</title>
    <style>/* AMD Red theme, professional styling */</style>
</head>
<body>
    <!-- Header with AMD branding -->
    <div class="header">AMD Battery Life Diagnostic Tool</div>
    
    <!-- Test Summary -->
    <div class="section">
        Test ID, Duration, Status, Parameters
    </div>
    
    <!-- System Information -->
    <div class="section">
        CPU, Memory, Battery, BIOS, OS
    </div>
    
    <!-- Test Results -->
    <div class="section">
        Test-specific findings and metrics
    </div>
    
    <!-- Power Analysis -->
    <div class="section">
        Power consumption statistics and charts
    </div>
    
    <!-- Process Analysis -->
    <div class="section">
        Top power-consuming processes table
    </div>
    
    <!-- Recommendations -->
    <div class="section">
        Optimization suggestions
    </div>
    
    <!-- Footer -->
    <div class="footer">Generated by AMD BLDT v2.9.0</div>
</body>
</html>
```

### JSON Data Format

```json
{
  "test_id": "test_20250213_120000",
  "test_type": "battery-assessment",
  "status": "completed",
  "start_time": 1707825600.0,
  "end_time": 1707826250.5,
  "duration": 650.5,
  "config": {
    "test_type": "battery-assessment",
    "duration": 600,
    "min_battery_charge": 90
  },
  "system_info": {
    "cpu": {...},
    "battery": {...}
  },
  "data": {
    "power_summary": {...},
    "battery_estimate": {...},
    "top_processes": [...]
  }
}
```

---

## Customization Guide

### Custom Test Types

Add a new test type:

```python
# In config.py
TEST_TYPES["my-custom-test"] = {
    "name": "My Custom Test",
    "duration": 1800,
    "description": "Custom diagnostic test"
}

# In test_orchestrator.py
def _run_my_custom_test(self, config: TestConfig) -> Dict:
    # Your test logic here
    return {
        "test_type": "my-custom-test",
        "results": {...}
    }
```

### Custom Report Template

Create a custom report:

```python
# In report_generator.py
class CustomReportGenerator(ReportGenerator):
    def generate_custom_report(self, data):
        html = f"""
        <!DOCTYPE html>
        <html>
        <head><title>Custom Report</title></head>
        <body>
            {self._generate_custom_section(data)}
        </body>
        </html>
        """
        return html
```

### Custom Metrics

Add custom power metrics:

```python
# In power_metrics.py
class ExtendedPowerCollector(AMDPowerCollector):
    def _collect_sample(self):
        sample = super()._collect_sample()
        # Add custom metrics
        sample.custom_metric = self._get_custom_metric()
        return sample
    
    def _get_custom_metric(self):
        # Your metric calculation
        return value
```

---

## Troubleshooting

### Common Issues

**Issue 1: "Module not found" errors**
```bash
# Solution: Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Issue 2: "Permission denied" accessing hardware**
```bash
# Solution: Run as Administrator
# Right-click start.bat → Run as Administrator
```

**Issue 3: "AMD CPU not detected"**
```python
# Verify: Check CPU vendor
python -c "from backend.system_info import AMDSystemCollector; print(AMDSystemCollector().get_cpu_info())"
```

**Issue 4: "Battery not detected"**
- Ensure device has a battery (not a desktop)
- Check Windows battery driver:
  ```powershell
  Get-WmiObject Win32_Battery
  ```

**Issue 5: "WMI access error"**
```powershell
# Restart WMI service
net stop winmgmt
net start winmgmt
```

### Debug Mode

Enable detailed logging:

```python
# In config.py
LOG_LEVEL = "DEBUG"
DEBUG = True

# View logs
type logs\app.log
```

### Performance Issues

If tests run slowly:

1. **Reduce sampling interval**:
   ```python
   # In test config
   sampling_interval = 2.0  # Instead of 1.0
   ```

2. **Reduce test duration**:
   ```python
   duration = 300  # 5 minutes instead of 10
   ```

3. **Close other applications**:
   - Browser tabs
   - Background services
   - Antivirus scans

### Report Generation Fails

If report generation fails:

```python
# Manually regenerate
from backend.report_generator import ReportGenerator
from pathlib import Path
import json

generator = ReportGenerator(Path("./reports"))
with open("./data/test_data.json", 'r') as f:
    data = json.load(f)

report_path = generator.generate_report(data)
print(f"Report: {report_path}")
```

---

## Advanced Topics

### Extending the API

Add a custom API endpoint:

```python
# In app.py
@app.route('/api/custom/endpoint', methods=['POST'])
def custom_endpoint():
    data = request.json
    # Your logic here
    return jsonify({'success': True, 'result': result})
```

### Database Integration

Add database storage:

```python
# Install: pip install sqlalchemy
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class TestResult(Base):
    __tablename__ = 'test_results'
    id = Column(Integer, primary_key=True)
    test_id = Column(String)
    test_type = Column(String)
    status = Column(String)
    # ... more columns

# Save to database
engine = create_engine('sqlite:///amd_battery.db')
Base.metadata.create_all(engine)
```

### Cloud Integration

Upload reports to cloud:

```python
# AWS S3 example
import boto3

s3 = boto3.client('s3')
s3.upload_file(report_path, 'my-bucket', 'reports/report.html')
```

---

## Version History

### v2.9.0 (December 2025)
- Initial production release
- Full AMD Ryzen support
- Four diagnostic tests
- HTML report generation
- REST API + WebSocket
- Real-time power monitoring

---

## Credits & License

**Developed for AMD Ryzen™ Processors**

© 2025 AMD Corporation. All rights reserved.

This tool is provided as-is for diagnostic purposes.
Not intended for production monitoring without proper testing.

AMD, Ryzen, EPYC, Threadripper, and Radeon are trademarks of Advanced Micro Devices, Inc.
