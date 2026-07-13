from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session
from app.crud import vpn_crud, user_crud
from app.schemas.vpn import VpnDB, VpnCreate
from app.api.validators import (
    check_vpn, check_demo, check_result_user, check_access_token)
from app.services.vpn import get_free_ip
from app.services.user import (
    oauth2_scheme, decode_access_token, private_public_key)
from app.tasks import new_wg_conf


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
    user_token = decode_access_token(token)
    telegram_id = check_access_token(user_token)
    result = await user_crud.get_telegram_id(telegram_id, session)
    result_user = check_result_user(result)
    check_vpn(result_user)
    check_demo(result_user.demo)
    ip = await get_free_ip(session)
    result_user.demo = False
    private_key, public_key = private_public_key()
    result = await vpn_crud.create(
        VpnCreate(
            user_id=result_user.id, ip=ip,
            private_key=private_key, public_key=public_key
        ), session)
    new_wg_conf.delay()
    return result
