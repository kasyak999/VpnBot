from telegram import Update
from telegram.ext import ContextTypes
from telegram.constants import ParseMode

from keyboards.main_keyboard import get_main_keyboard


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Команда /start приветствие"""
    message = (
        "👋 <b>Добро пожаловать</b>\n\n"
        "Для доступа войдите в свой аккаунт "
        "или создайте новый."
    )
    return await update.message.reply_text(
        message,
        reply_markup=get_main_keyboard(),
        parse_mode=ParseMode.HTML)
