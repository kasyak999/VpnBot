from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.user import oauth2_scheme, decode_access_token
from app.core.db import get_async_session
from app.crud import user_crud
from app.schemas.user import UserInfo
from app.tasks import new_task, add_peer_block, delete_peer_block


router = APIRouter(prefix='/account', tags=['Личный кабинет'])


@router.get(
    "/me",
    response_model=UserInfo,
    summary="Получить информацию о пользователе",
)
async def me(
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_async_session),
):
    """Получить информацию о пользователе"""
    telegram_id = decode_access_token(token)
    result_user = await user_crud.get_telegram_id(telegram_id, session)

    add_peer_block.delay('test', '1234567890', '10.0.0.254')  # 🔥 ВАЖНО
    # delete_peer_block.delay('123')

    return result_user
