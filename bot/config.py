import os

from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "")
SETTINGS_FILE = "user_settings.json"

API_URL ="https://open.er-api.com/v6/latest"

DEFAULT_BASE = "EUR"