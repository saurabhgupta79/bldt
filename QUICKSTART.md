# AMD Battery Diagnostic Tool - Quick Reference Card

## Installation (Windows)

### Quick Start
```
1. Extract amd_battery_tool.tar.gz
2. Double-click: start-enhanced.bat
3. Open browser: http://localhost:5000
```

### Manual Start
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install pywin32 wmi comtypes  # Optional
python app.py
```

## Common Issues & Fixes

| Issue | Fix |
|-------|-----|
| `pywin32==306 not found` | `pip install pywin32` (any version) |
| `Python not recognized` | Add Python to PATH, reinstall |
| `Permission denied` | Run as Administrator |
| `SSL certificate error` | `pip install --trusted-host pypi.org` |
| `WMI failed` | Skip it, tool still works: `pip install -r requirements.txt` |

## File Structure
```
amd_battery_tool/
├── start-enhanced.bat       # ← Double-click this!
├── requirements.txt         # Core packages
├── requirements-windows.txt # Windows packages
├── app.py                   # Main server
├── INSTALLATION.md          # Detailed install guide
└── backend/                 # Core modules
```

## Test Types

| Test | Duration | Purpose |
|------|----------|---------|
| Config Checker | 5 min | Validate power settings |
| Battery Assessment | 45-60 min | Estimate battery life |
| Software Hygiene | 45-60 min | Find power-hungry apps |
| Modern Standby | 20-30 min | Test sleep performance |

## API Quick Reference

```python
# Get system info
GET http://localhost:5000/api/system-info

# Start test
POST http://localhost:5000/api/tests/start
Body: {"test_type": "battery-assessment", "duration": 600}

# List reports
GET http://localhost:5000/api/reports

# View report
GET http://localhost:5000/api/reports/{test_id}/view
```

## Python Usage

```python
# System Info
from backend.system_info import AMDSystemCollector
collector = AMDSystemCollector()
info = collector.get_system_info()

# Power Monitoring
from backend.power_metrics import AMDPowerCollector
collector = AMDPowerCollector()
collector.start_collection()
# ... wait ...
collector.stop_collection()
stats = collector.get_power_statistics()

# Run Test
from backend.test_orchestrator import TestOrchestrator, TestConfig
orchestrator = TestOrchestrator(data_dir, reports_dir)
config = TestConfig(test_type="config-checker", duration=300)
result = orchestrator.run_test(config)
```

## Verification Commands

```powershell
# Check Python
python --version           # Should be 3.9+

# Check packages
pip list | findstr flask   # Check Flask installed
pip list | findstr psutil  # Check psutil installed

# Test imports
python -c "import flask; print('OK')"
python -c "import psutil; print('OK')"
python -c "from backend.system_info import AMDSystemCollector; print('OK')"

# Run examples
python examples.py
```

## AMD-Specific Features

- ✅ Ryzen 3/5/7/9 detection
- ✅ Zen architecture identification (Zen, Zen+, Zen 2, Zen 3, Zen 4)
- ✅ Precision Boost monitoring
- ✅ Cool'n'Quiet status
- ✅ C-State tracking (C0, C1, C2, C6)
- ✅ AMD Radeon GPU detection
- ✅ TDP estimation

## Support Files

- `README.md` - Main documentation
- `INSTALLATION.md` - Detailed installation help
- `DOCUMENTATION.md` - Complete technical docs
- `examples.py` - Usage examples

## Port & Access

- Web Interface: `http://localhost:5000`
- REST API: `http://localhost:5000/api/`
- WebSocket: `ws://localhost:5000`

## Minimum Requirements

- Windows 10+ (64-bit)
- Python 3.9+
- 4 GB RAM
- 500 MB disk space
- AMD CPU (recommended)

## Optional Windows Packages

Can run without these (reduced functionality):
- `pywin32` - Windows API access
- `wmi` - Hardware monitoring
- `comtypes` - COM interfaces

Install later with:
```powershell
pip install pywin32 wmi comtypes
```

## Quick Troubleshooting

1. **Installation failed?**
   - See INSTALLATION.md
   - Try: `pip install --upgrade pip`
   - Try: `pip cache purge`

2. **Server won't start?**
   - Check port 5000 is free
   - Run as Administrator
   - Check firewall settings

3. **Features limited?**
   - Install Windows packages: `pip install pywin32 wmi`
   - Restart application

4. **Still having issues?**
   - Run with verbose: `python app.py --verbose`
   - Check logs: `logs/app.log`
   - Run examples: `python examples.py`

---

**Version**: 2.9.0 | **Updated**: December 2025
