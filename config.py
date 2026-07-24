from pathlib import Path

# ==========================================
# PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATABASE_DIR = BASE_DIR / "database"

DATABASE_FILE = DATABASE_DIR / "lifeos.db"

ASSETS_DIR = BASE_DIR / "assets"

EXPORTS_DIR = BASE_DIR / "exports"

LOGS_DIR = BASE_DIR / "logs"