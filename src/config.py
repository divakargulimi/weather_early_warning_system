from pathlib import Path

# =====================================================
# Project Root
# =====================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# =====================================================
# Data Directories
# =====================================================

RAW_DATA = PROJECT_ROOT / "data" / "raw"
RAW_RAINFALL = RAW_DATA / "rainfall"
RAW_GIS = RAW_DATA / "gis"

INTERIM_DATA = PROJECT_ROOT / "data" / "interim"
PROCESSED_DATA = PROJECT_ROOT / "data" / "processed"

# =====================================================
# Output Directories
# =====================================================

OUTPUTS = PROJECT_ROOT / "outputs"

REPORTS = OUTPUTS / "reports"
FIGURES = OUTPUTS / "figures"
PREDICTIONS = OUTPUTS / "predictions"
LOGS = OUTPUTS / "logs"

# =====================================================
# Models
# =====================================================

MODELS = PROJECT_ROOT / "models"

# =====================================================
# Random Seed
# =====================================================

RANDOM_STATE = 42

# =====================================================
# Coordinate Reference System
# =====================================================

CRS = "EPSG:4326"