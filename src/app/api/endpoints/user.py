from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.db import get_async_session
from app.crud import user_crud
from app.schemas.user import UserDB, UserCreate


router = APIRouter(prefix='/users', tags=['Пользователи'])


@router.post(
    "/register",
    summary='Регистрация нового пользователя.',
    response_model=UserDB,
)
async def register(
    obj_in: UserCreate,
    session: AsyncSession = Depends(get_async_session),
):
    """
    **telegram_id** - ид\n
    **password** - пароль, нужен только если пользователю нужен
    доступ в админку
    """
    result = await user_crud.create(obj_in, session)
    return result
