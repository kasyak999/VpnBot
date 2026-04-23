from sqladmin import ModelView
from sqladmin.authentication import AuthenticationBackend
from starlette.requests import Request

from app.models import User, Vpn
from app.api.validators import check_password, check_username
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.db import engine
from app.services.user import access_token
from sqlalchemy.future import select
from sqlalchemy import inspect


class AdminAuth(AuthenticationBackend):
    """Авторизация для административного интерфейса"""
    async def login(self, request: Request) -> bool:
        form = await request.form()

        telegram_id = check_username(form.get("username"))
        async with AsyncSession(engine) as session:
            result = await session.execute(select(User).where(
                User.telegram_id == telegram_id,
                User.is_superuser.is_(True)))
            user = result.scalar_one_or_none()

        if not user:
            return False

        check_password(user, form.get("password"))
        request.session.update(access_token(user.telegram_id))
        return True

    async def logout(self, request: Request) -> bool:
        request.session.clear()
        return True

    async def authenticate(self, request: Request) -> bool:
        return "access_token" in request.session


def get_column_comments(model):
    """Получить комментарии к столбцам модели для отображения в админке"""
    mapper = inspect(model)
    labels = {}
    for column in mapper.columns:
        if column.comment:
            labels[column.name] = column.comment
    return labels


class UserAdmin(ModelView, model=User):
    """Административный интерфейс для модели User."""
    column_list = [
        User.id,
        User.telegram_id,
        User.username,
        User.created_at,
        User.is_superuser,
        User.vpn,
        User.demo,]
    name = "пользователь"
    name_plural = "Пользователи"
    column_labels = {**get_column_comments(User)}
    column_searchable_list = ['telegram_id']


class VpnAdmin(ModelView, model=Vpn):
    """Административный интерфейс для модели Vpn."""
    column_list = [
        Vpn.user_id, Vpn.created_at, Vpn.expires, Vpn.ip]
    name = "VPN"
    name_plural = "VPN"
    column_labels = {**get_column_comments(Vpn)}
