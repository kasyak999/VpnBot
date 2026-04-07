from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session
from app.crud import vpn_crud, user_crud
from app.schemas.vpn import VpnDB, VpnCreate
from app.api.validators import check_vpn
from app.services.vpn import get_free_ip
from app.services.user import oauth2_scheme, decode_access_token
from app.tasks import add_peer_block


router = APIRouter(prefix='/vpn', tags=['VPN'])


@router.post(
    "/add",
    summary='Добавление VPN для пользователя.',
    response_model=VpnDB,
)
async def add_vpn(
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_async_session),
):
    """Получить пробный VPN для пользователя."""
    telegram_id = decode_access_token(token)
    result_user = await user_crud.get_telegram_id(telegram_id, session)
    check_vpn(result_user.vpn)
    ip = await get_free_ip(session)
    result = await vpn_crud.create(
        VpnCreate(user_id=result_user.id, ip=ip), session)
    add_peer_block.delay(result.user.telegram_id, '1234567890', str(result.ip))

    return result
