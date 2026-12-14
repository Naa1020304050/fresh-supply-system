import os

DATABASE_URL = os.getenv("FRESH_DB", "sqlite:///./fresh_supply.db")
ADMIN_KEY = os.getenv("FRESH_ADMIN_KEY")
