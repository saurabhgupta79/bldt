"""
Quick import test - verifies all modules load without errors
"""

import sys

print("Testing imports...")

try:
    print("  [1/5] Testing config...")
    import config
    print("    ✓ config OK")
except Exception as e:
    print(f"    ✗ config FAILED: {e}")
    sys.exit(1)

try:
    print("  [2/5] Testing backend.system_info...")
    from backend.system_info import AMDSystemCollector
    print("    ✓ system_info OK")
except Exception as e:
    print(f"    ✗ system_info FAILED: {e}")
    sys.exit(1)

try:
    print("  [3/5] Testing backend.power_metrics...")
    from backend.power_metrics import AMDPowerCollector
    print("    ✓ power_metrics OK")
except Exception as e:
    print(f"    ✗ power_metrics FAILED: {e}")
    sys.exit(1)

try:
    print("  [4/5] Testing backend.test_orchestrator...")
    from backend.test_orchestrator import TestOrchestrator, TestConfig
    print("    ✓ test_orchestrator OK")
except Exception as e:
    print(f"    ✗ test_orchestrator FAILED: {e}")
    sys.exit(1)

try:
    print("  [5/5] Testing backend.report_generator...")
    from backend.report_generator import ReportGenerator
    print("    ✓ report_generator OK")
except Exception as e:
    print(f"    ✗ report_generator FAILED: {e}")
    sys.exit(1)

print("\n✓ All imports successful!")
print("\nYou can now run: python app.py")
