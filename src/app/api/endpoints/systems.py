from fastapi import APIRouter
from fastapi import Depends

# from sqlalchemy import text
# from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.db import get_async_session
from app.services.user import oauth2_scheme, decode_access_token
from app.crud import user_crud
from app.api.validators import check_admin, check_access_token
from app.tasks.vpn import new_wg_conf


# Создаем главный роутер для API
router = APIRouter(prefix='/systems', tags=['Системные'])


# @router.get(
#     '/ping_db',
#     summary='Проверка подключения к базе данных',
#     description=(
#         'Этот эндпоинт выполняет простой SQL-запрос `SELECT 1`, '
#         'чтобы убедиться, что соединение с базой данных установлено.'
#     ),
#     response_description='Статус соединения и результат запроса',
# )
# async def ping_db(
#     session: AsyncSession = Depends(get_async_session),
# ) -> dict:
#     """Проверка подключения к базе данных."""
#     try:
#         result = await session.execute(text('SELECT 1'))
#         return {'status': 'ok', 'result': result.scalar()}
#     except SQLAlchemyError as e:
#         return {'status': 'ошибка', 'detail': str(e)}


@router.post(
    "/reload",
    summary='Перезапись файла конфигурации.',
)
async def reload(
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_async_session),
):
    """
    Перезапись файла конфигурации.
    Этот эндпоинт позволяет перезаписать файл конфигурации WireGuard на
    основе текущих данных о VPN-подключениях в базе данных.
    Доступ к этому ресурсу имеют только администраторы.
    """
    user_token = decode_access_token(token)
    telegram_id = check_access_token(user_token)
    result_user = await user_crud.get_telegram_id(telegram_id, session)
    check_admin(result_user.is_superuser)
    new_wg_conf.delay()
    return (
        'Запрос на перезапись файла конфигурации успешно '
        'отправлен в очередь задач.')
