import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is not set in .env file")

# Database
DB_PATH = "data/user_data.db"

# Game settings
POINTS_PER_CORRECT = 10
POINTS_PER_HINT = -2
DAILY_RESET_HOUR = 0  # Midnight UTC

# API settings
RANDOM_QUESTIONS_LIMIT = 1000

# Admin (optional, for leaderboard reset)
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))
