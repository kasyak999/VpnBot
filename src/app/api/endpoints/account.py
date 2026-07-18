from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.user import oauth2_scheme, decode_access_token, hash_password
from app.services.vpn import generate_config
from app.core.db import get_async_session
from app.crud import user_crud
from app.schemas.user import UserInfo, UserUpdate
# from app.tasks import check_vpn_time, new_wg_conf
from app.api.validators import check_result_user, check_access_token


router = APIRouter(prefix='/account', tags=['Личный кабинет'])


async def authorization(
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_async_session),
):
    """Общая функция авторизации"""
    user_token = decode_access_token(token)
    telegram_id = check_access_token(user_token)
    result = await user_crud.get_telegram_id(telegram_id, session)
    result_user = check_result_user(result)
    return result_user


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
    return await authorization(token, session)


@router.post(
    "/file_config",
    summary='Создание конфигурационного файла для пользователя.',
    response_class=StreamingResponse,
)
async def file_config(
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_async_session),
):
    """Создание конфигурационного файла для пользователя."""
    result = await authorization(token, session)
    vpn = result.vpn[-1]
    zip_file = generate_config(vpn)

    return StreamingResponse(
        zip_file,
        media_type="application/zip",
        headers={
            "Content-Disposition":
                f'attachment; filename="{vpn.ip}.zip"'
        },
    )


@router.post(
    "/new_password",
    response_model=UserInfo,
    summary="Установить новый пароль",
    response_model_exclude_none=True,
)
async def new_password(
    obj_in: UserUpdate,
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_async_session),
):
    """Получить информацию о пользователе """
    result = await authorization(token, session)
    obj_in.hashed_password = hash_password(obj_in.hashed_password)
    await user_crud.update(result, obj_in, session)
    return result
