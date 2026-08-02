from telegram import Update
from telegram.ext import ContextTypes


ADMIN_ID = 821161368


async def admin_message(
    update: Update, context: ContextTypes.DEFAULT_TYPE
):
    """Отправка пользователю информации об оплате и активация доступа"""
    _, user_id, approved = update.callback_query.data.split(":")
    message_text_user = (
        "💸 Оплата подтверждена!\n\n"
        '✅ Хеш транзакции проверен и оплата успешно прошла.\n')
    message_text = (
        f"✅ Сообщение об оплате отправлено пользователю: {user_id}")

    if approved == "false":
        message_text_user = (
            "💸 Оплата отклонена!\n\n"
            '❌ Хеш транзакции проверен и оплата не прошла.\n'
        )
        message_text = (
            f"❌ Cообщение о отказе отправлено пользователю: {user_id}")

    await context.bot.send_message(
        chat_id=user_id,
        text=message_text_user
    )
    message = update.callback_query.message
    if message.photo:
        await update.callback_query.edit_message_caption(
            caption=message_text
        )
    else:
        await update.callback_query.edit_message_text(
            text=message_text
        )
