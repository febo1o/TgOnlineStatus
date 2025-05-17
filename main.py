import asyncio
from client import setup_telethon_client
from bot import send_notification
from config import BOT_TOKEN, MY_CHAT_ID
from aiogram import Bot, Dispatcher


async def main():
    # Инициализация Aiogram
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Инициализация Telethon
    telethon_client = await setup_telethon_client()

    print(f"Бот запущен! Уведомления будут приходить в чат {MY_CHAT_ID}")

    await asyncio.gather(
        telethon_client.run_until_disconnected(),
        dp.start_polling(bot)
    )


if __name__ == "__main__":
    asyncio.run(main())