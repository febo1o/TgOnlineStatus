from telethon.sessions import StringSession
from telethon import TelegramClient
import asyncio
import os
from dotenv import load_dotenv
from dotenv import set_key
import os

load_dotenv()

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")

async def main():
    async with TelegramClient(StringSession(), API_ID, API_HASH) as client:
        await client.start()
        session_str = client.session.save()
        os.environ["SESSION_STRING"] = session_str
        print(session_str)


asyncio.run(main())