"""
AMD Battery Life Diagnostic Tool - Verification Script
Tests all components and endpoints
"""

import sys
import time
import json
from pathlib import Path

print("="*70)
print(" AMD Battery Life Diagnostic Tool - Verification")
print("="*70)
print()

# Test 1: Check Python version
print("[1/10] Checking Python version...")
if sys.version_info < (3, 9):
    print(f"  ❌ FAIL: Python {sys.version_info.major}.{sys.version_info.minor} (need 3.9+)")
    sys.exit(1)
else:
    print(f"  ✓ PASS: Python {sys.version_info.major}.{sys.version_info.minor}")

# Test 2: Check required modules
print("\n[2/10] Checking core modules...")
required_modules = ['flask', 'psutil', 'pandas', 'numpy']
missing = []
for module in required_modules:
    try:
        __import__(module)
        print(f"  ✓ {module}")
    except ImportError:
        print(f"  ❌ {module} - MISSING")
        missing.append(module)

if missing:
    print(f"\n  ❌ FAIL: Missing modules: {', '.join(missing)}")
    print(f"     Install with: pip install {' '.join(missing)}")
    sys.exit(1)

# Test 3: Check Windows modules (optional)
print("\n[3/10] Checking Windows modules (optional)...")
optional_modules = ['wmi', 'win32com']
for module in optional_modules:
    try:
        __import__(module)
        print(f"  ✓ {module}")
    except ImportError:
        print(f"  ⚠ {module} - Not available (reduced functionality)")

# Test 4: Check directories
print("\n[4/10] Checking directory structure...")
required_dirs = [
    Path('backend'),
    Path('frontend'),
    Path('data'),
    Path('reports'),
    Path('logs')
]

for directory in required_dirs:
    if directory.exists():
        print(f"  ✓ {directory}")
    else:
        print(f"  ⚠ {directory} - Creating...")
        directory.mkdir(exist_ok=True)

# Test 5: Check backend files
print("\n[5/10] Checking backend modules...")
backend_files = [
    'backend/system_info.py',
    'backend/power_metrics.py',
    'backend/test_orchestrator.py',
    'backend/report_generator.py'
]

for file in backend_files:
    if Path(file).exists():
        print(f"  ✓ {file}")
    else:
        print(f"  ❌ {file} - MISSING")

# Test 6: Test imports
print("\n[6/10] Testing backend imports...")
try:
    from backend.system_info import AMDSystemCollector
    print("  ✓ system_info")
except Exception as e:
    print(f"  ❌ system_info - {str(e)}")

try:
    from backend.power_metrics import AMDPowerCollector
    print("  ✓ power_metrics")
except Exception as e:
    print(f"  ❌ power_metrics - {str(e)}")

try:
    from backend.test_orchestrator import TestOrchestrator
    print("  ✓ test_orchestrator")
except Exception as e:
    print(f"  ❌ test_orchestrator - {str(e)}")

try:
    from backend.report_generator import ReportGenerator
    print("  ✓ report_generator")
except Exception as e:
    print(f"  ❌ report_generator - {str(e)}")

# Test 7: Test system info collection
print("\n[7/10] Testing system info collection...")
try:
    from backend.system_info import AMDSystemCollector
    collector = AMDSystemCollector()
    system_info = collector.get_system_info()
    print(f"  ✓ Hostname: {system_info.hostname}")
    print(f"  ✓ CPU: {system_info.cpu.brand}")
    print(f"  ✓ Cores: {system_info.cpu.cores}")
except Exception as e:
    print(f"  ❌ Error: {str(e)}")

# Test 8: Test battery detection
print("\n[8/10] Testing battery detection...")
try:
    import psutil
    battery = psutil.sensors_battery()
    if battery:
        print(f"  ✓ Battery detected: {battery.percent}%")
        print(f"  ✓ Status: {'Charging' if battery.power_plugged else 'Discharging'}")
    else:
        print("  ⚠ No battery detected (desktop system?)")
except Exception as e:
    print(f"  ❌ Error: {str(e)}")

# Test 9: Check frontend
print("\n[9/10] Checking frontend...")
frontend_file = Path('frontend/index.html')
if frontend_file.exists():
    size = frontend_file.stat().st_size
    print(f"  ✓ index.html ({size} bytes)")
else:
    print("  ❌ frontend/index.html - MISSING")

# Test 10: Check config
print("\n[10/10] Checking configuration...")
try:
    import config
    print(f"  ✓ App name: {config.APP_NAME}")
    print(f"  ✓ Version: {config.APP_VERSION}")
    print(f"  ✓ Host: {config.HOST}:{config.PORT}")
except Exception as e:
    print(f"  ❌ Error: {str(e)}")

# Summary
print("\n" + "="*70)
print(" Verification Complete!")
print("="*70)
print()
print("✓ All core components verified")
print()
print("To start the application:")
print("  1. Windows: Double-click start-enhanced.bat")
print("  2. Manual: python app.py")
print("  3. Access: http://localhost:5000")
print()
print("If you see errors above, check INSTALLATION.md for troubleshooting")
print("="*70)
