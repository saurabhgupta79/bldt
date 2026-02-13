# AMD Battery Life Diagnostic Tool Configuration

import os
from pathlib import Path

# Base Directories
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"
LOGS_DIR = BASE_DIR / "logs"
TEMP_DIR = BASE_DIR / "temp"

# Create directories if they don't exist
for directory in [DATA_DIR, REPORTS_DIR, LOGS_DIR, TEMP_DIR]:
    directory.mkdir(exist_ok=True)

# Application Settings
APP_NAME = "AMD Battery Life Diagnostic Tool"
APP_VERSION = "2.9.0"
APP_DATE = "December 2025"

# Server Configuration
HOST = "127.0.0.1"
PORT = 5000
DEBUG = True

# Test Configuration
TEST_TYPES = {
    "config-checker": {
        "name": "System Configuration Checker",
        "duration": 300,  # 5 minutes
        "description": "Evaluates system configuration impacting power and performance"
    },
    "battery-assessment": {
        "name": "Battery Life Assessment",
        "duration": 2700,  # 45 minutes
        "description": "Analyzes battery life and power consumption"
    },
    "software-hygiene": {
        "name": "Software Hygiene Assessment",
        "duration": 3600,  # 60 minutes
        "description": "Evaluates software impact on battery life"
    },
    "modern-standby": {
        "name": "Modern Standby Test",
        "duration": 1200,  # 20 minutes
        "description": "Tests modern standby capabilities"
    }
}

# AMD Specific Settings
AMD_METRICS = {
    "cpu_power_states": ["C0", "C1", "C2", "C6"],
    "ryzen_features": ["Precision Boost", "Cool'n'Quiet", "Core Performance Boost"],
    "memory_configs": ["DDR4", "DDR5"],
    "integrated_graphics": ["Radeon Vega", "RDNA 2", "RDNA 3"]
}

# Data Collection Settings
SAMPLING_INTERVAL = 1.0  # seconds
MAX_SAMPLES = 10000
BUFFER_SIZE = 1000

# Battery Thresholds
MIN_BATTERY_CHARGE = 90  # percent
LOW_BATTERY_WARNING = 20  # percent

# Performance Counters
PERF_COUNTERS = {
    "cpu": [
        r"\Processor(_Total)\% Processor Time",
        r"\Processor(_Total)\% Idle Time",
        r"\Processor(_Total)\% C1 Time",
        r"\Processor(_Total)\% C2 Time",
        r"\Processor(_Total)\% C3 Time"
    ],
    "memory": [
        r"\Memory\Available MBytes",
        r"\Memory\% Committed Bytes In Use"
    ],
    "disk": [
        r"\PhysicalDisk(_Total)\% Disk Time",
        r"\PhysicalDisk(_Total)\Disk Bytes/sec"
    ],
    "battery": [
        r"\Power Meter\Power"
    ]
}

# Report Settings
REPORT_FORMATS = ["html", "json", "pdf"]
CHART_COLORS = {
    "amd_red": "#ED1C24",
    "amd_dark_red": "#C4161C",
    "success": "#28a745",
    "warning": "#ffc107",
    "error": "#dc3545",
    "info": "#17a2b8"
}

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>"
LOG_ROTATION = "10 MB"
LOG_RETENTION = "7 days"

# Windows API Settings
WMI_TIMEOUT = 30  # seconds
ETW_SESSION_NAME = "AMDBatteryDiagnostic"

# Export paths
EXPORT_FORMATS = {
    "report": REPORTS_DIR,
    "data": DATA_DIR,
    "logs": LOGS_DIR
}
