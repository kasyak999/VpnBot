from telegram import Update
from telegram.ext import ContextTypes
from keyboards.main_keyboard import get_main_keyboard


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Команда /start приветствие"""
    message = (
        'Вы можете войти в свой аккаунт или зарегистрироваться,\n'
        'если у вас его еще нет.')
    return await update.message.reply_text(
        message,
        reply_markup=get_main_keyboard())
