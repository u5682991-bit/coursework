"""
Configuration file for project paths and settings.
"""

import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent.parent

# Data directories
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
DB_DIR = DATA_DIR / "db"

# Output directories
OUTPUT_DIR = BASE_DIR / "output"
CHARTS_DIR = OUTPUT_DIR / "charts"
EXPORTS_DIR = OUTPUT_DIR / "exports"

# Logs
LOGS_DIR = BASE_DIR / "logs"
LOG_FILE = LOGS_DIR / "app.log"

# Database configuration
DB_PATH = DB_DIR / "covid_data.db"

# Data file
COVID_DATA_FILE = RAW_DATA_DIR / "owid-covid-data.csv"

# Logging configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
USER_ACTIVITY_LOG = LOGS_DIR / "user_activity.log"

# Chart settings
DEFAULT_CHART_WIDTH = 1200
DEFAULT_CHART_HEIGHT = 600
DEFAULT_CHART_THEME = "plotly"

# Application settings
APP_NAME = "COVID-19 Dashboard"
APP_VERSION = "1.0.0"

# Ensure directories exist
for directory in [RAW_DATA_DIR, PROCESSED_DATA_DIR, DB_DIR, 
                  CHARTS_DIR, EXPORTS_DIR, LOGS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)
