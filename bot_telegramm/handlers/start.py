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
    try:
        await context.bot.delete_message(
            chat_id=update.effective_chat.id,
            message_id=context.user_data["msg_id"]
        )
        context.user_data.pop("last_button", None)
    except Exception:
        pass
    msg = await update.message.reply_text(
        message,
        reply_markup=get_main_keyboard(),
        parse_mode=ParseMode.HTML
    )
    context.user_data["msg_id"] = msg.message_id
