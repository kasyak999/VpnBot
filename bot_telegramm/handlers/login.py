from telegram import Update
from telegram.ext import ContextTypes
from http import HTTPStatus

from keyboards.main_keyboard import get_main_keyboard, get_lk_keyboard
from services.api import ApiService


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


async def awaiting_password(
    update: Update, context: ContextTypes.DEFAULT_TYPE
):
    """ Обработчик для получения пароля"""
    telegram_id = update.message.from_user.id
    password = update.message.text
    # выключаем режим
    context.user_data["awaiting_password"] = False
    status, data = await ApiService.get_token(
        telegram_id, password)

    if status == HTTPStatus.OK:
        context.user_data["token"] = data.get("access_token")
        message = (
            "Вы успешно вошли в систему 🚀\n")
        keyboard = get_lk_keyboard()
    else:
        message = f"⛔️ Ошибка входа:\n{
            data.get('detail', 'Неизвестная ошибка')}"
        keyboard = get_main_keyboard()
    return message, keyboard


async def awaiting_password_register(
    update: Update, context: ContextTypes.DEFAULT_TYPE
):
    """ Обработчик для получения пароля при регистрации"""
    telegram_id = update.message.from_user.id
    password = update.message.text
    context.user_data["awaiting_password_register"] = False
    status, data = await ApiService.registration(
        telegram_id, password, update.message.from_user.username)
    if status == HTTPStatus.OK:
        message = "Вы успешно зарегистрированы 🚀"
    else:
        message = f"⛔️ Ошибка регистрации:\n{
            data.get('detail', 'Неизвестная ошибка')}"
    return message
