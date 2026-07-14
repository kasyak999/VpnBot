import ipaddress
from http import HTTPStatus
import io
import zipfile

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Vpn
from app.core.config import settings


async def get_free_ip(session: AsyncSession) -> str:
    """Получить свободный IP для нового VPN. Ищет в диапазоне"""
    network = ipaddress.ip_network("10.0.0.0/24")
    result = await session.execute(select(Vpn.ip).order_by(Vpn.ip))
    used_ips = set(result.scalars())

    for ip in network.hosts():  # исключает .0 и .255
        if ip == ipaddress.ip_address("10.0.0.1"):  # сервер
            continue
        if ip not in used_ips:
            return str(ip)

    raise HTTPException(
        status_code=HTTPStatus.BAD_REQUEST,
        detail=('Нет свободных IP.'))


def generate_config(vpn: Vpn) -> io.BytesIO:
    """Генерация файла настроек для WireGuard"""
    text = (
        "[Interface]\n"
        f"Address = {vpn.ip}/24\n"
        "DNS = 10.0.0.1\n"
        f"PrivateKey = {vpn.private_key}\n"
        "MTU = 1280\n"
        "\n"
        "[Peer]\n"
        "AllowedIPs = 0.0.0.0/0, ::/0\n"
        f"Endpoint = {settings.server_public_ip}:443\n"
        "PersistentKeepalive = 15\n"
        f"PublicKey = {settings.publickey}\n"
    )
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{vpn.ip}.conf", text)
    zip_buffer.seek(0)
    return zip_buffer
