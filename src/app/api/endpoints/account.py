from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.user import (
    oauth2_scheme, decode_access_token, hash_password, private_public_key)
from app.services.vpn import generate_config, get_free_ip
from app.core.db import get_async_session
from app.crud import user_crud, vpn_crud
from app.schemas.user import UserInfo, UserUpdate
from app.schemas.vpn import VpnDB, VpnCreate
from app.api.validators import (
    check_result_user, check_access_token, check_vpn, check_demo)
from app.tasks import new_wg_conf
# from app.tasks import check_vpn_time, new_wg_conf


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
    # Дописать проверку нужно что бы не было ошибки при отсутствии vpn у
    # пользователя
    zip_file = generate_config(vpn)

    return StreamingResponse(
        zip_file,
        media_type="application/zip",
        headers={
            "Content-Disposition":
                f'attachment; filename="{vpn.ip}.zip"'
        },
    )


@router.patch(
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


@router.post(
    "/add",
    summary='Добавление VPN доступ.',
    response_model=VpnDB,
)
async def add_vpn(
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_async_session),
):
    """Получить пробный VPN для пользователя."""
    result = await authorization(token, session)
    check_vpn(result)
    check_demo(result.demo)
    ip = await get_free_ip(session)
    result.demo = False
    private_key, public_key = private_public_key()
    end_result = await vpn_crud.create(
        VpnCreate(
            user_id=result.id, ip=ip,
            private_key=private_key, public_key=public_key
        ), session)
    new_wg_conf.delay()
    return end_result
