import os
from dotenv import load_dotenv

load_dotenv()

def env(key: str, default=None):
    return os.getenv(key, default)

OPENAI_API_KEY = env("OPENAI_API_KEY")
TELEGRAM_TOKEN = env("TELEGRAM_TOKEN")
MAX_HISTORY = int(env("MAX_HISTORY", 10))
