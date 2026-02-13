# AMD Battery Life Diagnostic Tool

A comprehensive diagnostic tool for monitoring and analyzing battery life on AMD-powered Windows systems. This production-ready tool provides detailed system analysis, power consumption monitoring, and software hygiene assessment.

## 🚀 Features

### Core Functionality
- **System Configuration Checker** - Validates power management settings and AMD-specific configurations
- **Battery Life Assessment** - Estimates battery life and monitors power consumption patterns
- **Software Hygiene Assessment** - Identifies applications impacting battery performance
- **Modern Standby Test** - Analyzes sleep state performance and battery drain

### AMD-Specific Features
- AMD Ryzen CPU detection and monitoring
- Precision Boost and Cool'n'Quiet status
- AMD Radeon GPU integration
- Zen architecture detection (Zen, Zen+, Zen 2, Zen 3, Zen 4)
- C-State monitoring (C0, C1, C2, C6)
- TDP estimation and power profiling

### Technical Capabilities
- Real-time power metrics collection
- Process-level power consumption analysis
- CPU frequency scaling monitoring
- Temperature monitoring
- Battery drain rate calculation
- Comprehensive HTML report generation
- RESTful API for integration
- WebSocket support for real-time updates

## 📦 Package Contents:

```
amd_battery_tool/
├── start-enhanced.bat       # ← WINDOWS: Double-click this!
├── app.py                   # Main Flask server
├── verify.py                # Verification script
├── frontend/
│   └── index.html          # Complete web interface
├── backend/
│   ├── system_info.py      # AMD system detection
│   ├── power_metrics.py    # Power monitoring
│   ├── test_orchestrator.py# Test management
│   └── report_generator.py # Report creation
├── requirements.txt         # Core dependencies
├── requirements-windows.txt # Windows packages
└── [docs...]               # Documentation
```

## 🚀 Quick Start:

### Windows (Recommended)
```bash
# Extract the archive
# Double-click: start-enhanced.bat
# Browser opens to: http://localhost:5000
```

### Manual Start
```powershell
# 1. Extract and navigate
cd amd_battery_tool

# 2. Create virtual environment
python -m venv venv

# 3. Activate
.\venv\Scripts\Activate.ps1

# 4. Install dependencies
pip install -r requirements.txt
pip install pywin32 wmi comtypes  # Optional

# 5. Verify installation
python verify.py

# 6. Start server
python app.py

# 7. Open browser
# Navigate to: http://localhost:5000
```

## 📋 Requirements

### System Requirements
- **Operating System**: Windows 10 or later (64-bit)
- **CPU**: AMD Ryzen, EPYC, or Threadripper processor
- **RAM**: 4 GB minimum (8 GB recommended)
- **Storage**: 500 MB free space for application and reports
- **Battery**: Required for battery-dependent tests

### Software Requirements
- Python 3.9 or later
- Administrator privileges (for hardware monitoring)
- Internet connection (for initial setup)

## 🔧 Installation

### Option 1: Automated Installation (Recommended)

1. **Download the tool**:
   ```powershell
   git clone https://github.com/your-org/amd-battery-tool.git
   cd amd-battery-tool
   ```

2. **Run the setup script**:
   ```powershell
   python setup.py install
   ```

3. **Start the application**:
   ```powershell
   python app.py
   ```

### Option 2: Manual Installation

1. **Create a virtual environment**:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

3. **Verify installation**:
   ```powershell
   python -c "from backend.system_info import AMDSystemCollector; print('Installation successful!')"
   ```

4. **Start the server**:
   ```powershell
   python app.py
   ```

5. **Access the application**:
   Open your browser and navigate to: `http://localhost:5000`

## 📖 Usage

### Web Interface

1. **Launch the application**:
   ```powershell
   python app.py
   ```

2. **Open browser** to `http://localhost:5000`

3. **Select a test** from the home screen

4. **Configure test parameters**:
   - Battery charge threshold
   - Test duration
   - Power source (AC/DC)
   - Data collection interval

5. **Run the test** and monitor progress

6. **View report** automatically generated after completion

### Command Line Interface

Run tests directly from command line:

```powershell
# System Configuration Check
python -m backend.test_orchestrator --type config-checker

# Battery Life Assessment (30 minutes)
python -m backend.test_orchestrator --type battery-assessment --duration 1800

# Software Hygiene (1 hour)
python -m backend.test_orchestrator --type software-hygiene --duration 3600

# Modern Standby Test
python -m backend.test_orchestrator --type modern-standby --duration 1200
```

### REST API

The tool provides a comprehensive REST API:

```python
# Get system information
GET http://localhost:5000/api/system-info

# Start a test
POST http://localhost:5000/api/tests/start
{
    "test_type": "battery-assessment",
    "duration": 600,
    "min_battery_charge": 90
}

# Get test status
GET http://localhost:5000/api/tests/status/{test_id}

# List all reports
GET http://localhost:5000/api/reports

# View a report
GET http://localhost:5000/api/reports/{test_id}/view

# Delete a report
DELETE http://localhost:5000/api/reports/{test_id}/delete
```

## 📊 Test Types

### 1. System Configuration Checker
**Duration**: ~5 minutes  
**Purpose**: Validates system configuration for optimal power efficiency

**Checks**:
- AMD Ryzen power management settings
- Windows power plan configuration
- PCIe ASPM settings
- USB selective suspend
- Device drivers status
- BIOS settings verification

### 2. Battery Life Assessment
**Duration**: 45-60 minutes (configurable)  
**Purpose**: Estimates battery life under current workload

**Features**:
- Real-time power consumption monitoring
- Battery drain rate calculation
- Battery life estimation
- Per-process power analysis
- CPU frequency scaling tracking
- Temperature monitoring

### 3. Software Hygiene Assessment
**Duration**: 45-60 minutes (configurable)  
**Purpose**: Identifies software impacting battery performance

**Analysis**:
- High power-consuming processes
- Excessive context switching
- Background activity analysis
- CPU C-State distribution
- WMI query activity
- Process recommendations

### 4. Modern Standby Test
**Duration**: 20-30 minutes (configurable)  
**Purpose**: Tests sleep state performance

**Metrics**:
- Battery drain during standby
- Wake source analysis
- Standby residency time
- Sleep state transitions

## 📈 Reports

### Report Contents

Each test generates a comprehensive HTML report including:

- **Test Summary**: Test type, duration, status
- **System Information**: CPU, memory, battery details
- **Test Results**: Detailed findings and metrics
- **Power Analysis**: Consumption patterns and statistics
- **Process Analysis**: Top power-consuming applications
- **Recommendations**: Optimization suggestions
- **Charts and Visualizations**: Power trends, C-State distribution

### Report Locations

- **HTML Reports**: `./reports/` directory
- **Raw Data**: `./data/` directory (JSON format)
- **Logs**: `./logs/` directory

### Viewing Reports

Reports can be accessed through:
1. Web interface: Navigate to "View Reports"
2. Direct file access: Open HTML file in browser
3. API: `GET /api/reports/{test_id}/view`

## 🔍 AMD-Specific Metrics

### CPU Monitoring
- **Detected CPUs**: Ryzen 3/5/7/9, Threadripper, EPYC
- **Architectures**: Zen, Zen+, Zen 2, Zen 3, Zen 4
- **Features Monitored**:
  - Precision Boost status
  - Core Performance Boost
  - AMD Cool'n'Quiet
  - AMD-V (Virtualization)
  - SVM (Secure Virtual Machine)

### Power States
- **C-States**: C0 (Active), C1 (Auto Halt), C2 (Stop Clock), C6 (Deep Sleep)
- **P-States**: CPU frequency scaling
- **Turbo States**: Boost frequency monitoring

### Graphics
- **AMD Radeon** detection and monitoring
- **RDNA architecture** identification
- **GPU power consumption** estimation

## 🛠️ Configuration

### Application Settings

Edit `config.py` to customize:

```python
# Server settings
HOST = "127.0.0.1"
PORT = 5000

# Test durations (seconds)
TEST_TYPES = {
    "config-checker": {"duration": 300},
    "battery-assessment": {"duration": 2700},
    "software-hygiene": {"duration": 3600},
    "modern-standby": {"duration": 1200}
}

# Data collection
SAMPLING_INTERVAL = 1.0  # seconds
MAX_SAMPLES = 10000

# Battery thresholds
MIN_BATTERY_CHARGE = 90  # percent
```

### Custom Reports

Create custom report templates by extending `ReportGenerator`:

```python
from backend.report_generator import ReportGenerator

class CustomReportGenerator(ReportGenerator):
    def generate_custom_report(self, data):
        # Your custom logic here
        pass
```

## 🐛 Troubleshooting

### Common Issues

**Issue**: "AMD CPU not detected"
- **Solution**: Ensure you're running on AMD hardware. Check CPU vendor in Device Manager.

**Issue**: "Permission denied" errors
- **Solution**: Run PowerShell as Administrator

**Issue**: "Battery not detected"
- **Solution**: Ensure device has a battery. Desktop systems won't work for battery tests.

**Issue**: "WMI access error"
- **Solution**: Verify WMI service is running: `Get-Service Winmgmt`

**Issue**: "Module import errors"
- **Solution**: Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`

### Debug Mode

Enable debug logging:

```python
# In config.py
LOG_LEVEL = "DEBUG"
DEBUG = True
```

View logs:
```powershell
type logs\app.log
```

### Diagnostics

Run system diagnostics:
```powershell
python -m backend.system_info
```

## 📝 API Documentation

### REST Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/system-info` | Get system information |
| GET | `/api/battery-status` | Get current battery status |
| GET | `/api/tests/available` | List available tests |
| POST | `/api/tests/start` | Start a new test |
| GET | `/api/tests/status/{id}` | Get test status |
| GET | `/api/reports` | List all reports |
| GET | `/api/reports/{id}/view` | View report |
| GET | `/api/reports/{id}/download` | Download report data |
| DELETE | `/api/reports/{id}/delete` | Delete report |
| POST | `/api/reports/{id}/regenerate` | Regenerate report |
| GET | `/api/power/current` | Get current power metrics |

### WebSocket Events

Connect to: `ws://localhost:5000`

**Client → Server**:
- `subscribe_power`: Subscribe to real-time power updates

**Server → Client**:
- `connected`: Connection established
- `test_progress`: Test progress update
- `test_complete`: Test finished
- `test_error`: Test error occurred
- `power_update`: Real-time power metrics

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'Add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

### Development Setup

```powershell
# Install dev dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/

# Run linting
flake8 backend/

# Format code
black backend/
```

## 📄 License

Copyright © 2025 AMD Corporation. All rights reserved.

This tool is provided for diagnostic and optimization purposes. Not for production system monitoring without proper testing.

## 🆘 Support

For issues, questions, or contributions:

- **GitHub Issues**: https://github.com/your-org/amd-battery-tool/issues
- **AMD Community**: https://community.amd.com
- **AMD Support**: https://www.amd.com/support

## 📚 Additional Resources

- **AMD Ryzen Documentation**: https://www.amd.com/ryzen
- **Power Management Guide**: https://docs.microsoft.com/windows/power
- **Windows Performance Analyzer**: https://docs.microsoft.com/windows-hardware/test/wpt/

## ✨ Acknowledgments

- AMD for Ryzen processor documentation
- Microsoft for Windows power management APIs
- Python community for excellent libraries

---

**Version**: 2.9.0  
**Last Updated**: December 2025  
**Developed for**: AMD Ryzen™ Processors
