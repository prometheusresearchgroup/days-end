import os
from dotenv import load_dotenv

load_dotenv()  # Load .env file for secrets

# Core Constants (from design docs)
REAL_TO_INGAME_DAY_RATIO = 25
BASE_WATER_L_PER_DAY = 2.2
BASE_CALORIES_PER_DAY = 1300
BASE_HEAT_WOOD_KG_PER_DAY = 3.0
HYGIENE_EXCESS_WATER_L_PER_PERSON = 2.5
EXPERTISE_K_FACTOR = 0.1  # Phase 1 example

# Server Settings
DB_URL = os.getenv("DB_URL", "sqlite:///./test.db")  # Default to SQLite for prototype
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key")  # For JWT/auth stubs