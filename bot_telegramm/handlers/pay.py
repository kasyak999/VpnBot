from telegram import Update
from telegram.ext import ContextTypes
from telegram.constants import ParseMode

from keyboards.main_keyboard import (
    get_pay_keyboard, get_info_keyboard, admin_message_keyboard
)
from .admin import ADMIN_ID


async def pay(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Оплата VPN"""
    message = (
        '💳 Стоимость подписки — 3 USDT / месяц\n\n'
        '📅 Доступ активируется сразу после оплаты\n'
        'и действует 30 дней\n\n'

        '💰 Как оплатить:\n'
        '1. Переведите 3 USDT на кошелёк ниже\n'
        '2. Нажмите кнопку «Подтвердить оплату»\n'
        '3. Введите хэш транзакции\n\n'

        '💼 Адрес для оплаты (USDT TRC20):\n'
        '<code>TX81zW4YEy2Jwf9NAHhYxz2bhF48Yu9Gy9</code>\n\n'

        '⚠️ Важно:\n'
        '• Используйте только сеть TRC20\n\n'

        '📩 После подтверждения платежа, доступ будет активирован\n\n'
    )
    await update.callback_query.edit_message_text(
        message,
        reply_markup=get_pay_keyboard(),
        parse_mode=ParseMode.HTML)


async def pay_now(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Подтверждение оплаты"""
    context.user_data["pay_confirmed"] = True
    message = (
        "🔐 <b>Подтверждение оплаты</b>\n\n"
        'Отправьте <b>хэш транзакции</b> сообщением в этот '
        'чат для проверки платежа.'
    )
    await update.callback_query.edit_message_text(
        message,
        reply_markup=get_info_keyboard("Назад 🔙"),
        parse_mode=ParseMode.HTML
    )


async def check_pay(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Проверка оплаты и активация доступа"""
    if update.message.text:
        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=(
                f"💸 Новая оплата!\n\n"
                f"User: {update.effective_user.id}\n"
                f"Hash: {update.message.text}"
            ),
            reply_markup=admin_message_keyboard(update.effective_user.id)
        )
    elif update.message.photo:
        photo = update.message.photo[-1]  # фото в максимальном качестве

        await context.bot.send_photo(
            chat_id=ADMIN_ID,
            photo=photo.file_id,
            caption=(
                f"💸 Новая оплата!\n\n"
                f"User: {update.effective_user.id}\n"
                f'Текст: {update.message.caption}'
            ),
            reply_markup=admin_message_keyboard(update.effective_user.id)
        )

    message = (
        "💸 <b>Продление доступа</b>\n\n"
        'После проверки хэша транзакции ваш доступ будет продлён '
        'на <b>30 дней</b>.\n\n'
        "⏳ Проверка обычно занимает до 3 часов.\n\n"
        "🔔 После проверки вы получите уведомление."
    )
    context.user_data["pay_confirmed"] = False

    return message, get_info_keyboard('ok')
