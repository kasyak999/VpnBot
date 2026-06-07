import io
import zipfile
from telegram import Update

from services.api import ApiService


async def generate_config(update: Update, token: str):
    """Генерация файла настроек"""
    query = update.callback_query
    await query.answer()

    status, data = await ApiService.get_user_account(
        token)
    text = (
        "[Interface]\n"
        f"Address = {data.get('vpn')[-1].get('ip')}/24\n"
        "DNS = 10.0.0.1\n"
        f"PrivateKey = {data.get('vpn')[-1].get('private_key')}\n"
        "MTU = 1280\n"
        'Jc = 4\n'
        'Jmin = 40\n'
        'Jmax = 70\n'
        'S1 = 15\n'
        'S2 = 24\n'
        'H1 = 128\n'
        'H2 = 256\n'
        'H3 = 512\n'
        'H4 = 1024\n'
        "\n"
        "[Peer]\n"
        "AllowedIPs = 0.0.0.0/0, ::/0\n"
        f"Endpoint = 186.246.46.26:443\n"
        "PersistentKeepalive = 15\n"
        f"PublicKey = phsZAtzKH2sXt5ZXQD2KDF0mOMqYAdGBuKRL9hIEniA=\n"
    )
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{data.get('vpn')[-1].get('ip')}.conf", text)
    zip_buffer.seek(0)

    await update.callback_query.message.reply_document(
        document=zip_buffer,
        filename=f"{data.get('vpn')[-1].get('ip')}.zip",
        caption="Zip-файл с конфигурацией",
    )
    del zip_buffer
