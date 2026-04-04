from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def get_main_keyboard(last_button=None):
    """Главная клавиатура"""
    keyboard = []
    if last_button != "login":
        keyboard.append(
            [InlineKeyboardButton("Войти", callback_data="login")])
    if last_button != "register":
        keyboard.append(
            [InlineKeyboardButton("Регистрация", callback_data="register")])
    return InlineKeyboardMarkup(keyboard)


def get_lk_keyboard(last_button=None):
    """Клавиатура для личного кабинета"""
    keyboard = []
    if last_button != "info":
        keyboard.append(
            [InlineKeyboardButton("Информация", callback_data="info")])
    if last_button != "get_vpn":
        keyboard.append(
            [InlineKeyboardButton("Получить VPN", callback_data="get_vpn")])
    if last_button != "pay":
        keyboard.append(
            [InlineKeyboardButton("Оплатить", callback_data="pay")])
    if last_button != "faq":
        keyboard.append(
            [InlineKeyboardButton("Вопрос / Ответ", callback_data="faq")])
    return InlineKeyboardMarkup(keyboard)


# def get_main_keyboard():
#     """Главная клавиатура"""
#     keyboard = [
#         [InlineKeyboardButton("Войти", callback_data="login")],
#         [InlineKeyboardButton("Регистрация", callback_data="register")],
#     ]
#     return InlineKeyboardMarkup(keyboard)


# def get_lk_keyboard():
#     """Клавиатура для личного кабинета"""
#     keyboard = [
#         [InlineKeyboardButton("Информация", callback_data="info")],
#         [InlineKeyboardButton("Получить VPN", callback_data="get_vpn")],
#         [InlineKeyboardButton("Оплатить", callback_data="pay")],
#     ]
#     return InlineKeyboardMarkup(keyboard)
