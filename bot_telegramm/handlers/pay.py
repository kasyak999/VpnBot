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
        '💳 Стоимость подписки — 2.5 USDT / месяц\n\n'
        '📅 Доступ активируется сразу после оплаты\n'
        'и действует 30 дней\n\n'

        '💰 Как оплатить:\n'
        '1. Переведите 2.5 USDT на кошелёк ниже\n'
        '2. Нажмите кнопку «Подтвердить оплату»\n'
        '3. Введите хэш транзакции\n\n'

        '💼 Адрес для оплаты (USDT TRC20):\n'
        '<code>TX81zW4YEy2Jwf9NAHhYxz2bhF48Yu9Gy9</code>\n\n'

        '⚠️ Важно:\n'
        '• Используйте только сеть TRC20\n\n'

        '📩 После подтверждения платежа доступ будет активирован\n\n'
    )
    await update.callback_query.edit_message_text(
        message,
        reply_markup=get_pay_keyboard(),
        parse_mode=ParseMode.HTML)


async def pay_now(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Подтверждение оплаты"""
    context.user_data["pay_confirmed"] = True
    await update.callback_query.edit_message_text(
        "Введите хэш транзакции",
        reply_markup=get_info_keyboard(),
        parse_mode=ParseMode.HTML
    )


async def check_pay(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Проверка оплаты и активация доступа"""
    tx_hash = update.message.text
    # отправляем админу
    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"💸 Новая оплата!\n\n"
             f"User: {update.effective_user.id}\n"
             f"Hash: {tx_hash}",
        reply_markup=admin_message_keyboard(update.effective_user.id)
    )

    message = (
        "💸 Ваш срок действия будет продлен на 30 дней после проверки"
        " хэша транзакции.\n\n"
        "⏳ Обычно проверка занимает до 3 часов.\n\n"
        "Вы получите уведомление о статусе оплаты."
    )
    context.user_data["pay_confirmed"] = False

    return message, get_info_keyboard()
