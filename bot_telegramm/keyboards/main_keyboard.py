from telegram import InlineKeyboardButton, InlineKeyboardMarkup


MAIN_BUTTONS = [
    ("login", "Войти"),
    ("register", "Регистрация"),
]

LK_BUTTONS = [
    ("info", "Информация"),
    ("add_vpn", "Получить доступ"),
    ("pay", "Оформить подписку"),
    ("faq", "Вопрос / Ответ"),
]


def get_main_keyboard(last_button=None):
    """Главная клавиатура"""
    keyboard = []
    for key, title in MAIN_BUTTONS:
        text = f"{title} ✔️" if key == last_button else title
        keyboard.append(
            [InlineKeyboardButton(text, callback_data=key)])
    return InlineKeyboardMarkup(keyboard)


def get_lk_keyboard(last_button=None):
    """Клавиатура для личного кабинета"""
    keyboard = []

    for key, title in LK_BUTTONS:
        text = f"{title} ✔️" if key == last_button else title
        keyboard.append(
            [InlineKeyboardButton(text, callback_data=key)])

    return InlineKeyboardMarkup(keyboard)
