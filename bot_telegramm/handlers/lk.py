import aiohttp
from http import HTTPStatus

from telegram import Update
from telegram.ext import ContextTypes
from telegram.constants import ParseMode

from keyboards.main_keyboard import get_main_keyboard, get_lk_keyboard
from handlers.login import DOMEN


async def faq(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Команда /start приветствие"""
    message = (
        '<b>Что делать если забыл пароль?</b>\n'
        'Обратитесь к администратору проекта, он сбросит ваш пароль.\n\n'
        '<b>Как получить VPN?</b>\n'
        'После входа в личный кабинет, нажмите кнопку "Получить VPN".\n\n'
        '<b>Как оплатить VPN?</b>\n'
        'После входа в личный кабинет, нажмите кнопку "Оплатить".\n\n'
        '<b>Сколько длится тестовый период?</b>\n'
        'Тестовый период длится 7 дней. '
        'После окончания тестового периода, вам необходимо оплатить.\n\n'
        '<b>Сколько стоит VPN?</b>\n'
        'Стоимость VPN 200 рублей в месяц.\n\n'
        )
    return await update.callback_query.edit_message_text(
        message,
        reply_markup=get_lk_keyboard(context.user_data.get("last_button")),
        parse_mode=ParseMode.HTML)


async def lk_token(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Команда /lk_token показать токен"""
    token = context.user_data.get("token")
    keyboard = get_main_keyboard()
    url = f"{DOMEN}/api/account/test"
    headers = {"Authorization": f"Bearer {token}"}
    telegram_id = update.effective_user.id
    async with aiohttp.ClientSession() as session:
        response = await session.get(url, headers=headers)

    if response.status == HTTPStatus.OK:
        data = await response.json()
        message = (
            f'Ваш телеграм ID: {telegram_id}\n'
            # f"Ваш токен: {data.get('token', 'Токен не найден')}"
        )
        keyboard = get_lk_keyboard(context.user_data.get("last_button"))
    else:
        data = await response.json()
        message = f"⛔️ Ошибка входа:\n{
            data.get('detail', 'Неизвестная ошибка')}"
    return await update.callback_query.edit_message_text(
            message,
            reply_markup=keyboard)


async def pay(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Оплата VPN"""
    message = (
        "Необходимо оплатить VPN, чтобы продолжить пользоваться сервисом.\n\n"
        "Для оплаты перейдите по ссылке:\n\n"
        'https://finance.ozon.ru/apps/sbp/ozonbankpay/019d59c7-ef82-73a1-9111-66c5e1873c45'
        "\n\nВнесите сумму 200 рублей и следуйте инструкциям на сайте оплаты.\n\n")
    await update.callback_query.edit_message_text(
        message,
        reply_markup=get_lk_keyboard(context.user_data.get("last_button")),
        parse_mode=ParseMode.HTML)


async def add_vpn(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ Получить VPN"""
    token = context.user_data.get("token")
    keyboard = get_main_keyboard()
    url = f"{DOMEN}/api/vpn/add"
    headers = {"Authorization": f"Bearer {token}"}
    async with aiohttp.ClientSession() as session:
        response = await session.post(url, headers=headers)
    if response.status == HTTPStatus.OK:
        data = await response.json()
        message = (
            'Ваш VPN успешно добавлен!\n'
        )
        keyboard = get_lk_keyboard(context.user_data.get("last_button"))
    elif response.status == HTTPStatus.BAD_REQUEST:
        data = await response.json()
        message = f"{data.get('detail', 'Неизвестная ошибка')}"
        keyboard = get_lk_keyboard(context.user_data.get("last_button"))
    else:
        data = await response.json()
        message = f"⛔️ Ошибка входа:\n{
            data.get('detail', 'Неизвестная ошибка')}"

    return await update.callback_query.edit_message_text(
            message,
            reply_markup=keyboard,
            parse_mode=ParseMode.HTML)
