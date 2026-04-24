from http import HTTPStatus
import io
import zipfile

from telegram import Update
from telegram.ext import ContextTypes
from telegram.constants import ParseMode

from keyboards.main_keyboard import get_main_keyboard, get_lk_keyboard
from services.api import ApiService


async def faq(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Команда /start приветствие"""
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
        "1. Скачайте приложение WireGuard\n"
        "2. Импортируйте полученный конфигурационный файл (zip)\n\n"

        "📱 <b>На каких устройствах работает?</b>\n"
        "Android, iOS, Windows и Linux\n"
    )
    return await update.callback_query.edit_message_text(
        message,
        reply_markup=get_lk_keyboard(context.user_data.get("last_button")),
        parse_mode=ParseMode.HTML)


async def pay(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Оплата VPN"""
    message = (
        '💳 Стоимость подписки — 2.5 USDT / месяц\n\n'
        '📅 Доступ активируется сразу после оплаты\n'
        'и действует 30 дней\n\n'

        '💰 Как оплатить:\n'
        '1. Переведите 2.5 USDT на кошелёк ниже\n'
        '2. Отправьте хэш транзакции или скриншот оплаты\n\n'

        '💼 Адрес для оплаты (USDT TRC20):\n'
        '<code>TX81zW4YEy2Jwf9NAHhYxz2bhF48Yu9Gy9</code>\n\n'

        '⚠️ Важно:\n'
        '• Используйте только сеть TRC20\n\n'

        '📩 После подтверждения платежа доступ будет активирован\n\n'
    )
    await update.callback_query.edit_message_text(
        message,
        reply_markup=get_lk_keyboard(context.user_data.get("last_button")),
        parse_mode=ParseMode.HTML)


async def lk_token(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Команда /lk_token показать токен"""
    await update.callback_query.edit_message_text(
        "⏳ подождите...", reply_markup=get_lk_keyboard())

    token = context.user_data.get("token")
    keyboard = get_main_keyboard()
    telegram_id = update.effective_user.id
    username = update.effective_user.username
    status, data = await ApiService.get_user_account(token)

    if status == HTTPStatus.OK:
        vpn_list = data.get("vpn") or []
        if vpn_list:
            expires = ""
            for vpn in vpn_list:
                expires += f'до {vpn.get("expires")}\n'
        else:
            if data.get("demo"):
                expires = "Пробный доступ доступен"
            else:
                expires = "Доступ не активен"

        message = ""
        if username:
            message += (f'🎫 Username: <b>{username}</b>\n' if username else "")
        message += (
            f'🆔 Telegram ID: <b>{telegram_id}</b>\n\n'
            f'📅 Срок действия: <b>{expires}</b>'
        )

        if not vpn_list and not data.get("demo"):
            message += '\n💳 Для продолжения необходимо оформить подписку\n'
        keyboard = get_lk_keyboard(context.user_data.get("last_button"))
    else:
        message = f"⛔️ Ошибка входа:\n{
            data.get('detail', 'Неизвестная ошибка')}"
    return await update.callback_query.edit_message_text(
            message,
            reply_markup=keyboard,
            parse_mode=ParseMode.HTML)


async def add_vpn(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Получить VPN"""
    await update.callback_query.edit_message_text(
        "⏳ подождите...", reply_markup=get_lk_keyboard())

    token = context.user_data.get("token")
    keyboard = get_main_keyboard()
    file = False
    status, data = await ApiService.add_vpn(token)
    if status == HTTPStatus.OK:
        message = (
            "✅ <b>Доступ к сервису успешно активирован!</b>\n\n"
            "📲 Чтобы начать пользоваться:\n"
            "1. Установите приложение <b>WireGuard</b>\n"
            "2. Импортируйте полученный ZIP-файл с конфигурацией\n\n"
            "📱 <b>WireGuard доступен на:</b>\n"
            "Android, iOS, Windows и Linux\n\n"
            "ℹ️ Нажмите кнопку «Информация», чтобы узнать дату окончания "
            "тестового периода"
        )
        keyboard = get_lk_keyboard(context.user_data.get("last_button"))
        file = True
    elif status == HTTPStatus.BAD_REQUEST:
        message = f"{data.get('detail', 'Неизвестная ошибка')}"
        keyboard = get_lk_keyboard(context.user_data.get("last_button"))
        file = False
    else:
        message = f"⛔️ Ошибка входа:\n{
            data.get('detail', 'Неизвестная ошибка')}"

    if file:
        status, data = await ApiService.get_user_account(token)
        text = (
            "[Interface]\n"
            f"Address = {data.get('vpn')[-1].get('ip')}/24\n"
            "DNS = 8.8.8.8\n"
            f"PrivateKey = {data.get('vpn')[-1].get('private_key')}\n"
            "MTU = 1280\n"
            "\n"
            "[Peer]\n"
            "AllowedIPs = 0.0.0.0/0\n"
            f"Endpoint = 89.110.75.220:443\n"
            "PersistentKeepalive = 15\n"
            f"PublicKey = ouy16xZUKHl0UnquVzv5MEQF/UXm9FwKIh5UlTFJRQg=\n"
        )
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("wg0.conf", text)
        zip_buffer.seek(0)

        await update.callback_query.message.reply_document(
            document=zip_buffer,
            filename="wg0.zip",
            caption="Zip-файл с конфигурацией VPN",
        )
        del zip_buffer

    return await update.callback_query.edit_message_text(
            message,
            reply_markup=keyboard,
            parse_mode=ParseMode.HTML)
