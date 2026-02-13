# AMD Battery Life Diagnostic Tool - Installation Guide

## Quick Installation (Windows)

### Method 1: Automated Installation (Recommended)

1. **Extract the package**:
   ```
   Right-click amd_battery_tool.tar.gz → Extract All
   ```

2. **Run the installer**:
   ```
   Double-click start.bat
   ```
   
   The script will automatically:
   - Check Python version
   - Create virtual environment
   - Install all dependencies
   - Start the application

3. **Access the tool**:
   - Open browser to `http://localhost:5000`

### Method 2: Manual Installation

1. **Open PowerShell as Administrator**

2. **Navigate to the extracted folder**:
   ```powershell
   cd path\to\amd_battery_tool
   ```

3. **Create virtual environment**:
   ```powershell
   python -m venv venv
   ```

4. **Activate virtual environment**:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   
   If you get an execution policy error:
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

5. **Upgrade pip**:
   ```powershell
   python -m pip install --upgrade pip setuptools wheel
   ```

6. **Install core dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

7. **Install Windows-specific packages**:
   ```powershell
   pip install pywin32
   pip install wmi
   pip install comtypes
   ```
   
   Or install all at once:
   ```powershell
   pip install -r requirements-windows.txt
   ```

8. **Start the application**:
   ```powershell
   python app.py
   ```

## Troubleshooting Common Installation Issues

### Issue 1: "Python is not recognized"

**Problem**: Python is not in PATH

**Solution**:
1. Reinstall Python from python.org
2. During installation, check "Add Python to PATH"
3. Or manually add Python to PATH:
   ```
   Control Panel → System → Advanced → Environment Variables
   Add: C:\Users\YourName\AppData\Local\Programs\Python\Python3x
   ```

### Issue 2: "pywin32==306 not found"

**Problem**: Exact version not available

**Solutions**:

**Option A: Use any available version**
```powershell
pip install pywin32
```

**Option B: Specify a working version**
```powershell
pip install pywin32>=305
```

**Option C: Use pre-built binary**
1. Download from: https://github.com/mhammond/pywin32/releases
2. Install: `pip install pywin32-xxx-cpxx-cpxxm-win_amd64.whl`

### Issue 3: "WMI installation failed"

**Problem**: WMI package installation error

**Solutions**:

**Option A: Use alternative source**
```powershell
pip install wmi --no-cache-dir
```

**Option B: Install from GitHub**
```powershell
pip install git+https://github.com/tjguk/wmi.git
```

**Option C: Skip WMI (limited functionality)**
The tool will still work with reduced features:
```powershell
# Just skip the windows requirements
pip install -r requirements.txt
python app.py
```

### Issue 4: "Permission Denied"

**Problem**: Need administrator rights

**Solution**:
1. Right-click PowerShell → "Run as Administrator"
2. Or right-click start.bat → "Run as Administrator"

### Issue 5: "Module not found" errors

**Problem**: Dependencies not installed in venv

**Solution**:
```powershell
# Make sure venv is activated
.\venv\Scripts\Activate.ps1

# Reinstall dependencies
pip install --force-reinstall -r requirements.txt
pip install pywin32 wmi comtypes
```

### Issue 6: "SSL Certificate Error"

**Problem**: Corporate proxy or firewall

**Solution**:
```powershell
# Trust PyPI
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt

# Or configure proxy
set HTTP_PROXY=http://your-proxy:port
set HTTPS_PROXY=http://your-proxy:port
```

### Issue 7: "Microsoft Visual C++ Required"

**Problem**: Missing C++ build tools (for some packages)

**Solution**:
1. Download: https://visualstudio.microsoft.com/visual-cpp-build-tools/
2. Install "Desktop development with C++"
3. Retry installation

### Issue 8: "Failed building wheel"

**Problem**: Package needs compilation

**Solution**:
```powershell
# Use pre-built binaries
pip install --only-binary :all: package-name

# Or install build tools (see Issue 7)
```

## Verification Steps

After installation, verify everything works:

```powershell
# 1. Check Python
python --version
# Should show: Python 3.9.x or higher

# 2. Check virtual environment
where python
# Should show: ...\amd_battery_tool\venv\Scripts\python.exe

# 3. Test imports
python -c "import flask; print('Flask OK')"
python -c "import psutil; print('psutil OK')"

# 4. Test WMI (Windows only)
python -c "import wmi; print('WMI OK')"

# 5. Test system detection
python -c "from backend.system_info import AMDSystemCollector; print('System collector OK')"

# 6. Run examples
python examples.py
```

## Minimal Installation (Without Windows Packages)

If Windows packages fail, you can still run with limited functionality:

```powershell
# Install only core requirements
pip install flask flask-cors flask-socketio psutil pandas numpy jinja2

# Start application
python app.py
```

**Note**: Without WMI and pywin32:
- ✅ Basic system info will work
- ✅ CPU and battery monitoring via psutil
- ✅ Power estimation
- ❌ Detailed WMI hardware queries
- ❌ Temperature monitoring (may be limited)
- ❌ Some AMD-specific features

## Alternative: Using Conda

If pip installation fails, try Conda:

```powershell
# Install Miniconda: https://docs.conda.io/en/latest/miniconda.html

# Create environment
conda create -n amd_battery python=3.11

# Activate
conda activate amd_battery

# Install packages
conda install flask psutil pandas numpy matplotlib
pip install flask-cors flask-socketio

# Install Windows packages
pip install pywin32 wmi comtypes

# Run
python app.py
```

## Network/Proxy Configuration

For corporate environments:

```powershell
# Configure pip to use proxy
pip config set global.proxy http://proxy.company.com:8080

# Or set environment variables
$env:HTTP_PROXY = "http://proxy.company.com:8080"
$env:HTTPS_PROXY = "http://proxy.company.com:8080"

# Install with proxy
pip install -r requirements.txt
```

## Offline Installation

If you need to install without internet:

1. **On a machine with internet**:
   ```powershell
   pip download -r requirements.txt -d packages
   pip download pywin32 wmi comtypes -d packages
   ```

2. **Copy the `packages` folder to offline machine**

3. **On offline machine**:
   ```powershell
   pip install --no-index --find-links=packages -r requirements.txt
   pip install --no-index --find-links=packages pywin32 wmi comtypes
   ```

## Still Having Issues?

### Check System Requirements

Minimum requirements:
- ✅ Windows 10 or later (64-bit)
- ✅ Python 3.9 or later
- ✅ 4 GB RAM
- ✅ 500 MB free disk space
- ✅ AMD CPU (for full functionality)

### Get Detailed Error Information

```powershell
# Run with verbose output
pip install -r requirements.txt -v

# Check pip version
pip --version

# Check installed packages
pip list

# Check for package conflicts
pip check
```

### Clean Installation

If all else fails, start fresh:

```powershell
# Remove virtual environment
Remove-Item -Recurse -Force venv

# Clear pip cache
pip cache purge

# Start from step 1
```

## Contact & Support

If you encounter issues not covered here:

1. Check the main README.md for documentation
2. Review DOCUMENTATION.md for detailed information
3. Run examples.py to test individual components
4. Check GitHub issues (if available)

## Quick Reference - Installation Commands

```powershell
# Full installation (recommended)
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
pip install pywin32 wmi comtypes
python app.py

# Minimal installation
pip install flask flask-cors flask-socketio psutil pandas numpy
python app.py

# Troubleshooting
pip install --upgrade pip setuptools wheel
pip install --force-reinstall -r requirements.txt
pip cache purge
```

## Success Indicators

You'll know installation is successful when:

✅ Virtual environment activates without errors
✅ All pip installs complete successfully  
✅ `python app.py` starts without import errors
✅ Browser opens to http://localhost:5000
✅ System information displays in the UI
✅ Tests can be started and run

---

**Last Updated**: December 2025  
**Version**: 2.9.0
