from telethon import TelegramClient, events
from telethon.sessions import StringSession
from telethon.tl.types import UserStatusOnline, UserStatusOffline
from config import API_ID, API_HASH, SESSION_STRING, TARGET_USER_IDS
from bot import send_notification
import asyncio
from datetime import datetime

user_cache = {}

client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH)


async def setup_telethon_client():
    await client.start()
    print("Telethon client started!")

    # Предварительная загрузка информации о пользователях
    # for user_id in TARGET_USER_IDS:
    #     try:
    #         user = await client.get_entity(user_id)
    #         user_cache[user_id] = {
    #             'status': user.status,
    #             'username': user.username,
    #             'first_name': getattr(user, 'first_name', ''),
    #             'last_name': getattr(user, 'last_name', '')
    #         }
    #     except Exception as e:
    #         print(f"Ошибка загрузки пользователя {user_id}: {e}")
    #         user_cache[user_id] = {'status': None}

    return client


@client.on(events.UserUpdate)
async def handle_user_status(event):
    try:
        user = await event.get_user()
        if user is None:
            print("User is None")
            return

        user_id = user.id
        if user_id not in TARGET_USER_IDS:
            print("User is not in TARGET_USER_IDS: {}".format(user_id))
            return

        old_status = user_cache.get(user_id, {}).get('status')
        new_status = user.status

        user_cache[user_id] = {
            'status': new_status,
            'username': user.username,
            'first_name': getattr(user, 'first_name', ''),
            'last_name': getattr(user, 'last_name', '')
        }

        username = f"@{user.username}" if user.username else \
            f"{getattr(user, 'first_name', '')} {getattr(user, 'last_name', '')}".strip()

        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if isinstance(old_status, UserStatusOffline) and isinstance(new_status, UserStatusOnline):
            await send_notification(f"🟢 {username} онлайн\nID: {user_id}\nВремя: {current_time}")

        elif isinstance(old_status, UserStatusOnline) and isinstance(new_status, UserStatusOffline):
            await send_notification(f"🔴 {username} оффлайн\nID: {user_id}\nВремя: {current_time}")

    except Exception as e:
        print(f"Ошибка обработки обновления: {e}")