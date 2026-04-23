from telegram import Update
from telegram.ext import (
    ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler,
    MessageHandler, filters
)
import os
from dotenv import load_dotenv

from handlers import (
    start, login, registration, login_handler, lk_token, faq, pay,
    add_vpn
)


load_dotenv()
TOKEN_BOT = os.getenv('TOKEN_BOT')


async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Главный callback-router."""
    query = update.callback_query
    await query.answer()

    if context.user_data.get("last_button") == query.data:
        await update.callback_query.answer()
        return
    context.user_data["last_button"] = query.data

    if query.data == "login":
        return await login(update, context)
    elif query.data == "register":
        return await registration(update, context)
    elif query.data == "info":
        return await lk_token(update, context)
    elif query.data == "faq":
        return await faq(update, context)
    elif query.data == "pay":
        return await pay(update, context)
    elif query.data == "add_vpn":
        return await add_vpn(update, context)


def main():
    application = ApplicationBuilder().token(TOKEN_BOT).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(menu_callback))
    application.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND, login_handler))
    application.run_polling()


if __name__ == "__main__":
    main()
