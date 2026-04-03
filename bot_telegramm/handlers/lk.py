from telegram import Update
from telegram.ext import ContextTypes
import aiohttp
from http import HTTPStatus
from keyboards.main_keyboard import get_main_keyboard, get_lk_keyboard
from handlers.login import DOMEN


async def lk_token(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Команда /lk_token показать токен"""
    token = context.user_data.get("token")
    keyboard = get_main_keyboard()
    url = f"{DOMEN}/api/account/test"
    headers = {"Authorization": f"Bearer {token}"}
    async with aiohttp.ClientSession() as session:
        response = await session.get(url, headers=headers)

    if response.status == HTTPStatus.OK:
        data = await response.json()
        message = (
            'Тестовый периуд VPN сервиса активен до 2023-12-31.\n'
            f"Ваш токен: {data.get('token', 'Токен не найден')}"
        )
        keyboard = get_lk_keyboard()
    else:
        data = await response.json()
        message = f"⛔️ Ошибка входа:\n{
            data.get('detail', 'Неизвестная ошибка')}"
    return await update.callback_query.edit_message_text(
            message,
            reply_markup=keyboard)
