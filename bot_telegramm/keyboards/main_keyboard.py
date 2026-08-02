from telegram import InlineKeyboardButton, InlineKeyboardMarkup


MAIN_BUTTONS = [
    ("login", "🔑 Войти в аккаунт"),
    ("register", "🆕 Зарегистрироваться"),
]

LK_BUTTONS = [
    ("info", "ℹ️ Информация"),
    ("add_vpn", "⚙️ Получить доступ"),
    ("pay", "💳 Оформить подписку"),
    ("new_pass", "🔐 Сменить пароль"),
]


def get_main_keyboard(last_button=None):
    """Главная клавиатура"""
    keyboard = []
    for key, title in MAIN_BUTTONS:
        text = f"{title} 👈" if key == last_button else title
        keyboard.append(
            [InlineKeyboardButton(text, callback_data=key)])

    return InlineKeyboardMarkup(keyboard)


def get_lk_keyboard(last_button=None):
    """Клавиатура для личного кабинета"""
    keyboard = []

    for key, title in LK_BUTTONS:
        text = f"{title} 👈" if key == last_button else title
        keyboard.append(
            [InlineKeyboardButton(text, callback_data=key)])

    keyboard.append(
        [InlineKeyboardButton(
            text="❓ Вопрос / Ответ",
            url="https://bot-telega.ddns.net/faq"
        )]
    )

    keyboard.append(
        [InlineKeyboardButton(
            text="💻 Как подключиться?",
            url="https://bot-telega.ddns.net/how_to_connect"
        )]
    )
    return InlineKeyboardMarkup(keyboard)


def get_pay_keyboard():
    """Клавиатура для оплаты"""
    keyboard = [
        [InlineKeyboardButton(
            "✅ Подтвердить оплату", callback_data="pay_now")],
        [InlineKeyboardButton("Назад 🔙", callback_data="info")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_info_keyboard(text):
    """Клавиатура назад для информации"""
    keyboard = [
        [InlineKeyboardButton(text, callback_data="info")],
    ]
    return InlineKeyboardMarkup(keyboard)


def admin_message_keyboard(user_id):
    """Клавиатура для админки"""
    keyboard = [
        [InlineKeyboardButton(
            "✅ Ок",
            callback_data=f"admin_message:{user_id}:true")],
        [InlineKeyboardButton(
            "❌ Отмена",
            callback_data=f"admin_message:{user_id}:false")],
    ]
    return InlineKeyboardMarkup(keyboard)
