import os
from dotenv import load_dotenv

load_dotenv()

# Telethon
API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
SESSION_STRING = os.getenv("SESSION_STRING")

# Aiogram
BOT_TOKEN = os.getenv("BOT_TOKEN")

TARGET_USER_IDS = [int(x.strip()) for x in os.getenv("TARGET_USER_IDS").split(",")]
print(TARGET_USER_IDS)
MY_CHAT_ID = int(os.getenv("MY_CHAT_ID"))