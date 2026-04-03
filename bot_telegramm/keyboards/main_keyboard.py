from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def get_main_keyboard():
    """Главная клавиатура"""
    keyboard = [
        [InlineKeyboardButton("Войти", callback_data="login")],
        [InlineKeyboardButton("Регистрация", callback_data="register")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_lk_keyboard():
    """Клавиатура для личного кабинета"""
    keyboard = [
        [InlineKeyboardButton("Информация", callback_data="info")],
        [InlineKeyboardButton("Тест", callback_data="lk_token")],
        [InlineKeyboardButton("Получить VPN", callback_data="get_vpn")],
        [InlineKeyboardButton("Оплатить", callback_data="pay")],
    ]
    return InlineKeyboardMarkup(keyboard)
