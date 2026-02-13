# 🚀 AMD Battery Diagnostic Tool - START HERE

## First Time Setup (5 minutes)

### Step 1: Extract the Package
```
Right-click amd_battery_tool_v2.9.0_fixed.tar.gz → Extract All
```

### Step 2: Quick Start (Windows)
```
Option A (Easiest):
  Double-click: start-enhanced.bat
  
Option B (Manual):
  1. Open PowerShell in the extracted folder
  2. Run: python -m venv venv
  3. Run: .\venv\Scripts\Activate.ps1
  4. Run: pip install -r requirements.txt
  5. Run: python test_imports.py  (verify imports work)
  6. Run: python app.py
```

### Step 3: Open Browser
```
Navigate to: http://localhost:5000
```

You should see the AMD Battery Diagnostic Tool interface!

---

## What You'll See

### Main Interface
- **Sidebar**: System information and navigation
- **Home**: Four diagnostic test options
- **Reports**: View past test results
- **Support**: Help and resources

### Four Tests Available

1. **System Configuration Checker** (~5 min)
   - Validates power settings
   - Checks AMD configurations
   - Reviews drivers and BIOS

2. **Battery Life Assessment** (~45-60 min)
   - Estimates battery life
   - Monitors power consumption
   - Analyzes usage patterns

3. **Software Hygiene Assessment** (~45-60 min)
   - Finds power-hungry apps
   - Identifies background activity
   - Recommends optimizations

4. **Modern Standby Test** (~20-30 min)
   - Tests sleep performance
   - Measures battery drain during standby

---

## Running Your First Test

1. **Click** on a test card (e.g., "System Configuration Checker")

2. **Configure** test parameters:
   - Power source (AC/DC)
   - Minimum battery level
   - Test duration

3. **Check** prerequisites:
   - ✓ AMD CPU detected
   - ✓ Battery level sufficient
   - ✓ Power source correct

4. **Click** "START TEST"

5. **Wait** for completion:
   - Progress bar shows status
   - Real-time updates displayed
   - Estimated time remaining shown

6. **View** the report:
   - Automatically generated HTML report
   - Detailed findings and metrics
   - Optimization recommendations

---

## Troubleshooting

### Problem: "Python not found"
**Solution**: 
```
Install Python 3.9+ from: https://www.python.org/downloads/
During install, check "Add Python to PATH"
```

### Problem: "pip install failed"
**Solution**:
```powershell
# Try without Windows packages
pip install -r requirements.txt

# Tool still works with reduced features
# Add Windows packages later:
pip install pywin32 wmi comtypes
```

### Problem: "Server won't start"
**Solution**:
```powershell
# Check if port 5000 is in use
netstat -ano | findstr :5000

# Verify installation
python verify.py

# Check logs
type logs\app.log
```

### Problem: "Can't access http://localhost:5000"
**Solution**:
```
1. Check server is running (terminal shows "Running on...")
2. Try: http://127.0.0.1:5000
3. Check firewall settings
4. Ensure no other app using port 5000
```

### Problem: "Import errors"
**Solution**:
```powershell
# Make sure virtual environment is activated
.\venv\Scripts\Activate.ps1

# Test imports first
python test_imports.py

# If that works, reinstall dependencies
pip install --force-reinstall -r requirements.txt

# Try again
python app.py
```

---

## File Locations

### Your Test Data
```
data/           # Test results (JSON)
reports/        # HTML reports
logs/           # Application logs
```

### View Reports
```
1. Click "View Reports" in sidebar
2. Or directly open: reports/*.html
3. Or via API: http://localhost:5000/api/reports
```

### Export Data
```
Reports include:
- HTML (readable in browser)
- JSON (raw data for analysis)
- Can be copied/moved anywhere
```

---

## System Requirements

✓ Windows 10+ (64-bit)
✓ Python 3.9 or later
✓ 4 GB RAM minimum
✓ 500 MB disk space
✓ AMD CPU (recommended)

---

## Next Steps

### Run Verification
```powershell
python verify.py
```
This checks all components are working.

### Read Documentation
- `README.md` - Main documentation
- `INSTALLATION.md` - Detailed install help
- `DOCUMENTATION.md` - Technical details
- `QUICKSTART.md` - Quick reference

### Try Examples
```powershell
python examples.py
```
Shows how to use the tool programmatically.

---

## Support

### Common Questions

**Q: Do I need an AMD CPU?**
A: Recommended but not required. Works on any system with reduced features.

**Q: Can I run on a desktop?**
A: Yes, but battery tests won't work (no battery).

**Q: How long do tests take?**
A: Config Checker: 5 min, Battery/Hygiene: 45-60 min, Standby: 20-30 min

**Q: Can I run multiple tests?**
A: Yes, but run them sequentially, not at the same time.

**Q: Are reports saved automatically?**
A: Yes, in the `reports/` directory.

**Q: Can I export data?**
A: Yes, reports are standard HTML/JSON files.

### Get Help

- **Documentation**: See included .md files
- **AMD Support**: https://www.amd.com/support
- **Community**: https://community.amd.com
- **Logs**: Check `logs/app.log` for errors

---

## Quick Reference

### Start Server
```powershell
python app.py
```

### Access Interface
```
http://localhost:5000
```

### Stop Server
```
Press Ctrl+C in terminal
```

### Restart After Changes
```powershell
# Stop server (Ctrl+C)
python app.py
```

---

## Important Notes

⚠️ **Administrator Rights**: Some features require admin rights
⚠️ **Battery Tests**: Require unplugged laptop with sufficient charge
⚠️ **Test Duration**: Don't interrupt tests once started
⚠️ **Disk Space**: Tests generate data, ensure sufficient space

✓ **Safe to Run**: Tool only reads system data, doesn't modify anything
✓ **Privacy**: All data stays local, nothing sent to internet
✓ **Open Source**: All code is readable in the package

---

## Success Checklist

After following this guide, you should have:

- [x] Extracted the package
- [x] Installed Python (if needed)
- [x] Created virtual environment
- [x] Installed dependencies
- [x] Started the server
- [x] Opened the web interface
- [x] Ran a test successfully
- [x] Viewed a report

If all checked, you're ready to use the AMD Battery Diagnostic Tool!

---

**Version**: 2.9.0  
**Last Updated**: December 2025  
**For**: AMD Ryzen™ Processors

**Need help?** See INSTALLATION.md for detailed troubleshooting.
