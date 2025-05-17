from aiogram import Bot
from config import BOT_TOKEN, MY_CHAT_ID
import asyncio

bot = Bot(token=BOT_TOKEN)

async def send_notification(text: str):
    try:
        await bot.send_message(
            chat_id=MY_CHAT_ID,
            text=text,
            disable_web_page_preview=True
        )
    except Exception as e:
        print(f"Ошибка отправки уведомления: {e}")