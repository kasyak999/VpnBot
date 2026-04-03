from telegram import Update
from telegram.ext import (
    ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler,
    MessageHandler, filters
)
import os
from dotenv import load_dotenv
from pprint import pprint

from handlers import (
    start, login, login_handler, lk_token
)


load_dotenv()
TOKEN_BOT = os.getenv('TOKEN_BOT')


async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Главный callback-router."""
    query = update.callback_query
    await query.answer()

    if query.data == "login":
        return await login(update, context)
    elif query.data == "info":
        return await lk_token(update, context)


def main():
    application = ApplicationBuilder().token(TOKEN_BOT).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(menu_callback))
    application.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND, login_handler))
    application.run_polling()


if __name__ == "__main__":
    main()
