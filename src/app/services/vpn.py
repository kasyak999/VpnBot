import ipaddress
from sqlalchemy import select
from app.models import Vpn
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from http import HTTPStatus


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
