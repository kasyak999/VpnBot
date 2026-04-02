from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.db import get_async_session
from app.crud import user_crud
from app.schemas.user import UserDB, UserCreate, UserToken

from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from app.api.validators import check_password, check_username
from app.services.user import decode_access_token


router = APIRouter(prefix='/users', tags=['Пользователи'])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/users/login")


@router.post(
    "/register",
    summary='Регистрация нового пользователя.',
    response_model=UserDB,
    response_model_exclude_none=True,
)
async def register(
    obj_in: UserCreate,
    session: AsyncSession = Depends(get_async_session),
):
    """
    **telegram_id** - ид\n
    **password** - пароль
    """
    result = await user_crud.create(obj_in, session)
    return result


@router.post(
    "/login",
    summary='Авторизация пользователя и выдача JWT токена.',
    response_model=UserToken,
)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: AsyncSession = Depends(get_async_session),
):
    """Авторизация пользователя и выдача JWT токена."""
    telegram_id = check_username(form_data.username)
    result = await user_crud.get_telegram_id_and_password(telegram_id, session)
    check_password(result, form_data.password)
    return decode_access_token(form_data.username)


@router.get("/test")
async def test(token: str = Depends(oauth2_scheme)):
    return {"token": token}
