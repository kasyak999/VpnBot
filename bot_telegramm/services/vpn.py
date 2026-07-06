import io
import zipfile
from telegram import Update

from services.api import ApiService, PUBLICKEY, SERVER_PUBLIC_IP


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
        "\n"
        "[Peer]\n"
        "AllowedIPs = 0.0.0.0/0, ::/0\n"
        f"Endpoint = {SERVER_PUBLIC_IP}:443\n"
        "PersistentKeepalive = 15\n"
        f"PublicKey = {PUBLICKEY}\n"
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
