import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the BOT_TOKEN and ADMIN_ID from the environment
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = os.getenv("ADMIN_ID")

if not BOT_TOKEN or BOT_TOKEN == "your_bot_token_here":
    raise ValueError("BOT_TOKEN is not properly set in the .env file. Please add your actual Telegram Bot Token.")
