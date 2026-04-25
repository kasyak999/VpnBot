from telegram import Update
from telegram.ext import ContextTypes


ADMIN_ID = 821161368


async def admin_message_true(
    update: Update, context: ContextTypes.DEFAULT_TYPE
):
    """Отправка пользователю информации об оплате и активация доступа"""
    user_id = int(update.callback_query.data.split(":")[1])
    await context.bot.send_message(
        chat_id=user_id,
        text=(
            "💸 Оплата подтверждена!\n\n"
            '✅ Хеш транзакции проверен и оплата успешно прошла.\n')
    )
    await update.callback_query.edit_message_text(
        f"✅ Cообщение о оплате отправлено пользователю: {user_id}",
    )


async def admin_message_false(
    update: Update, context: ContextTypes.DEFAULT_TYPE
):
    """Отправка пользователю информации об оплате и активация доступа"""
    user_id = int(update.callback_query.data.split(":")[1])
    await context.bot.send_message(
        chat_id=user_id,
        text=(
            "💸 Оплата отклонена!\n\n"
            '❌ Хеш транзакции проверен и оплата не прошла.\n')
    )
    await update.callback_query.edit_message_text(
        f"❌ Cообщение о отказе отправлено пользователю: {user_id}",
    )
