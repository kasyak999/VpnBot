from telegram import Update
from telegram.ext import ContextTypes
import aiohttp
from http import HTTPStatus

from keyboards.main_keyboard import get_main_keyboard, get_lk_keyboard


DOMEN = 'http://127.0.0.1:8000'


async def registration(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Команда регистрации нового пользователя"""
    context.user_data["awaiting_password_register"] = True
    await update.callback_query.edit_message_text(
        "Придумайте пароль:"
    )


async def login(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Команда /login вход в аккаунт"""
    context.user_data["awaiting_password"] = True
    await update.callback_query.edit_message_text(
        "Введите пароль:"
    )


async def login_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Обработчик для получения пароля"""
    # Проверяем, ждём ли пароль
    keyboard = get_main_keyboard(context.user_data.get("last_button"))
    message = (
        "⛔️ Неизвестная команда. Пожалуйста, "
        "используйте кнопки для навигации.")

    if context.user_data.get("awaiting_password"):
        telegram_id = update.message.from_user.id
        password = update.message.text
        # выключаем режим
        context.user_data["awaiting_password"] = False

        url = f"{DOMEN}/api/users/login"
        async with aiohttp.ClientSession() as session:
            response = await session.post(url, data={
                "username": telegram_id,
                "password": password
            })
        if response.status == HTTPStatus.OK:
            data = await response.json()
            context.user_data["token"] = data.get("access_token")
            message = (
                "Вы успешно вошли в систему 🚀\n")
            keyboard = get_lk_keyboard()
        else:
            data = await response.json()
            message = f"⛔️ Ошибка входа:\n{
                data.get('detail', 'Неизвестная ошибка')}"
            keyboard = get_main_keyboard()

    elif context.user_data.get("awaiting_password_register"):
        telegram_id = update.message.from_user.id
        password = update.message.text
        context.user_data["awaiting_password_register"] = False
        url = f"{DOMEN}/api/users/register"
        async with aiohttp.ClientSession() as session:
            response = await session.post(url, json={
                "telegram_id": telegram_id,
                "password": password
            })
        if response.status == HTTPStatus.OK:
            message = "Вы успешно зарегистрированы 🚀"
        else:
            data = await response.json()
            message = f"⛔️ Ошибка регистрации:\n{
                data.get('detail', 'Неизвестная ошибка')}"

    return await update.message.reply_text(
        message,
        reply_markup=keyboard)
