from http import HTTPStatus

from telegram import Update
from telegram.ext import ContextTypes
from telegram.constants import ParseMode

from keyboards.main_keyboard import (
    get_main_keyboard, get_lk_keyboard
)
from services.api import ApiService


async def faq(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Вопросы и ответы"""
    message = (
        "❓ <b>Часто задаваемые вопросы</b>\n\n"
        "🔐 <b>Что делать, если забыл пароль?</b>\n"
        "Обратитесь к администратору — он сбросит ваш пароль.\n\n"

        "🚀 <b>Как получить доступ?</b>\n"
        "Нажмите кнопку «Получить доступ».\n"
        "Пробный период — 7 дней, после окончания требуется подписка.\n\n"

        "💳 <b>Как оплатить?</b>\n"
        "Нажмите кнопку «Оформить подписку» и следуйте инструкции.\n\n"

        "🧪 <b>Сколько длится тестовый период?</b>\n"
        "7 дней. После окончания требуется оформление подписки.\n\n"

        "💰 <b>Сколько стоит?</b>\n"
        "Подписка — 2.5 USDT в месяц.\n\n"

        "📲 <b>Как подключиться?</b>\n"
        "1. Скачайте приложение <b>WireGuard</b>\n"
        "2. Импортируйте полученный конфигурационный файл (zip)\n\n"

        "📱 <b>На каких устройствах работает?</b>\n"
        "Android, iOS, Windows и Linux\n"
    )
    return await update.callback_query.edit_message_text(
        message,
        reply_markup=get_lk_keyboard(context.user_data.get("last_button")),
        parse_mode=ParseMode.HTML)


async def lk_token(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Команда /lk_token показать токен"""
    await update.callback_query.edit_message_text(
        "⏳ подождите...", reply_markup=get_lk_keyboard())
    context.user_data["pay_confirmed"] = False
    token = context.user_data.get("token")
    keyboard = get_main_keyboard()
    telegram_id = update.effective_user.id
    username = update.effective_user.username
    status, data = await ApiService.get_user_account(token)

    if status == HTTPStatus.OK:
        vpn_list = data.get("vpn") or []
        expires = ""
        validity_period = ''
        message = ""
        if vpn_list:
            for vpn in vpn_list:
                expires += f'до <b>{vpn.get("expires")}</b>\n'
            validity_period = f'📅 Срок действия: {expires}'

        if username:
            message += f'🎫 Username: <b>{username}</b>\n' if username else ""
        message += (
            f'🆔 Telegram ID: <b>{telegram_id}</b>\n\n'
            'Используйте ваш Telegram ID и пароль для авторизации на '
            'официальном сайте: '
            f'<a href="https://bot-telega.ddns.net/">bot-telega.ddns.net</a>'
            '\nХраните эти данные в безопасности и не передавайте '
            'их третьим лицам.\n\n'
        )

        if vpn_list:
            message += f'{validity_period}\n\n'
        else:
            message += (
                "⚠️ У вас нет активного доступа.\n"
                "Нажмите кнопку «Получить доступ»\n\n"
            )

        keyboard = get_lk_keyboard(context.user_data.get("last_button"))
    else:
        message = f"{data.get('error', 'Неизвестная ошибка')}"
    return await update.callback_query.edit_message_text(
        message,
        reply_markup=keyboard,
        parse_mode=ParseMode.HTML)


async def add_vpn(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Получить VPN"""
    await update.callback_query.edit_message_text(
        "⏳ подождите...", reply_markup=get_lk_keyboard())

    token = context.user_data.get("token")
    keyboard = get_lk_keyboard(context.user_data.get("last_button"))
    status, data = await ApiService.add_vpn(token)
    message = f"{data.get('error', 'Неизвестная ошибка')}"
    if status == HTTPStatus.OK or status == HTTPStatus.CONFLICT:
        if status == HTTPStatus.OK:
            message = "✅ <b>Доступ к сервису активирован.</b>\n\n"
        else:
            message = f'{data.get('error', 'Неизвестная ошибка')}\n\n'
        message += (
            "📲 Чтобы начать пользоваться:\n"
            "1. Установите приложение <b>WireGuard</b>\n"
            "2. Импортируйте полученный ZIP-файл с конфигурацией\n\n"
            "📱 <b>WireGuard</b> доступен на:\n"
            "Android, iOS, Windows и Linux"
        )
        status, zip_data, filename = await ApiService.generate_config(token)
        if status == HTTPStatus.OK:
            await update.callback_query.message.reply_document(
                document=zip_data,
                filename=filename,
                caption="Zip-файл с конфигурацией",
            )

    elif status == HTTPStatus.PAYMENT_REQUIRED:
        pass
    else:
        keyboard = get_main_keyboard()

    return await update.callback_query.edit_message_text(
        message,
        reply_markup=keyboard,
        parse_mode=ParseMode.HTML)
