import logging
from aiogram import Bot
from aiogram.exceptions import TelegramAPIError
from src.config import settings


bot = Bot(token=settings.private_bot_token)


async def notify_admin(message: str):
    try:
        await bot.send_message(chat_id=settings.admin_user_id, text=message)
    except TelegramAPIError as e:
        logging.error(f"Failed to send Telegram notification: {e}")
    except Exception as e:
        logging.error(f"Unexpected error sending Telegram notification: {e}")

