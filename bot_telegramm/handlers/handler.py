from telegram import Update
from telegram.ext import ContextTypes
from telegram.constants import ParseMode

from keyboards.main_keyboard import get_main_keyboard
from .login import awaiting_password, awaiting_password_register
from .pay import check_pay
from .lk import awaiting_new_password


async def handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Обработчик для получения пароля"""
    keyboard = get_main_keyboard()
    message = (
        "⛔️ Неизвестная команда. Пожалуйста, "
        "используйте кнопки для навигации.")
    if context.user_data.get("msg_id"):
        loading_msg = await context.bot.edit_message_text(
            chat_id=update.effective_chat.id,
            message_id=context.user_data.get("msg_id"),
            text="⏳ подождите...",
            reply_markup=keyboard)
    else:
        loading_msg = await update.message.reply_text(
            "⏳ подождите...", reply_markup=keyboard)
        context.user_data["msg_id"] = loading_msg.message_id

    if context.user_data.get("awaiting_password"):
        message, keyboard = await awaiting_password(update, context)
    elif context.user_data.get("awaiting_password_register"):
        message = await awaiting_password_register(update, context)
    elif context.user_data.get("pay_confirmed"):
        message, keyboard = await check_pay(update, context)
    elif context.user_data.get("awaiting_new_password"):
        message, keyboard = await awaiting_new_password(update, context)

    return await loading_msg.edit_text(
        message,
        reply_markup=keyboard,
        parse_mode=ParseMode.HTML)
