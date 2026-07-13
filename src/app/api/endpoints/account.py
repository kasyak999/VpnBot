from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.user import oauth2_scheme, decode_access_token
from app.core.db import get_async_session
from app.crud import user_crud
from app.schemas.user import UserInfo
# from app.tasks import check_vpn_time, new_wg_conf
from app.api.validators import check_result_user, check_access_token


router = APIRouter(prefix='/account', tags=['Личный кабинет'])


@router.get(
    "/me",
    response_model=UserInfo,
    summary="Получить информацию о пользователе",
    response_model_exclude_none=True,
)
async def me(
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_async_session),
):
    """Получить информацию о пользователе """
    user_token = decode_access_token(token)
    telegram_id = check_access_token(user_token)
    result = await user_crud.get_telegram_id(telegram_id, session)
    result_user = check_result_user(result)
    # private_public_key.delay()
    return result_user
