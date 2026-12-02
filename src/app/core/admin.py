from datetime import timezone
from zoneinfo import ZoneInfo

from jose import JWTError, jwt
from sqlalchemy import inspect
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqladmin import ModelView
from sqladmin.authentication import AuthenticationBackend
from sqladmin.filters import BooleanFilter
from starlette.requests import Request

from app.api.validators import check_username
from app.core.config import settings
from app.core.db import engine
from app.models import User, Vpn
from app.services.user import ALGORITHM, access_token, verify_password


def to_moscow(dt):
    """Преобразовать время в московское"""
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(
        ZoneInfo("Europe/Moscow")).strftime("%d.%m.%Y %H:%M:%S %Z")


def get_column_comments(model):
    """Получить комментарии к столбцам модели для отображения в админке"""
    mapper = inspect(model)
    labels = {}
    for column in mapper.columns:
        if column.comment:
            labels[column.name] = column.comment
    return labels


class AdminAuth(AuthenticationBackend):
    """Авторизация для административного интерфейса"""
    async def login(self, request: Request) -> bool:
        """"оверяем пароль и создаем сессию"""
        form = await request.form()

        telegram_id = check_username(str(form.get("username")))
        async with AsyncSession(engine) as session:
            result = await session.execute(select(User).where(
                User.telegram_id == telegram_id,
                User.is_superuser.is_(True)))
            user = result.scalar_one_or_none()
        if not user:
            request.state.error_username = "Пользователь не найден"
            return False

        if verify_password(str(form.get("password")), user.hashed_password):
            request.session.update(access_token(str(user.telegram_id)))
            return True
        else:
            request.state.error_password = "Неверный пароль"
            return False

    async def authenticate(self, request: Request) -> bool:
        """Проверяем сессию при каждом клике внутри админки"""
        token = request.session.get("access_token")
        if not token:
            return False

        try:
            payload = jwt.decode(
                token,
                settings.secret,
                algorithms=[ALGORITHM],
            )

            telegram_id = int(payload["sub"])

            async with AsyncSession(engine) as session:
                result = await session.execute(
                    select(User).where(
                        User.telegram_id == telegram_id,
                        User.is_superuser.is_(True),
                    )
                )
                user = result.scalar_one_or_none()

            if user is None:
                request.session.clear()
                return False

            return True

        except (JWTError, KeyError, TypeError, ValueError):
            request.session.clear()
            return False

    async def logout(self, request: Request) -> bool:
        """Очищаем сессию при выходе"""
        request.session.clear()
        return True


class UserAdmin(ModelView, model=User):
    """Административный интерфейс для модели User."""
    column_list = [
        User.telegram_id,
        User.username,
        User.is_superuser,
        User.vpn,
        User.demo,
        User.info,
    ]
    name = "пользователь"
    name_plural = "Пользователи"
    column_labels = {**get_column_comments(User)}
    column_searchable_list = ['telegram_id']
    column_formatters = {
        User.created_at: lambda m, _: to_moscow(m.created_at)}
    column_formatters_detail = column_formatters
    form_excluded_columns = [
        'created_at', 'hashed_password', 'telegram_id', 'vpn', 'username']
    can_create = False
    column_filters = [
        BooleanFilter(User.is_superuser, title="Права администратора"),
        BooleanFilter(User.demo, title="Доступ демо"),
    ]
    column_sortable_list = [
        User.username,
        User.demo,
        User.is_superuser,
    ]


class VpnAdmin(ModelView, model=Vpn):
    """Административный интерфейс для модели Vpn."""
    column_list = [
        Vpn.user,
        Vpn.expires,
        Vpn.ip
    ]
    name = "VPN"
    name_plural = "VPN"
    column_labels = {**get_column_comments(Vpn)}
    column_formatters = {
        Vpn.created_at: lambda m, _: to_moscow(m.created_at),
        Vpn.expires: lambda m, _: to_moscow(m.expires),
        Vpn.user: lambda m, _: m.user.username if m.user.username else (
            m.user.telegram_id)}
    column_formatters_detail = column_formatters
    form_excluded_columns = [
        'created_at', 'ip', 'private_key', 'public_key', 'user']
    can_create = False  # запрет на создание новых записей через админку
    column_sortable_list = [
        Vpn.expires,
        Vpn.ip,
    ]

    async def on_model_change(
        self, data, model, is_created, request: Request
    ):
        """Преобразовать время в UTC перед сохранением в базу данных"""
        if "expires" in data and data["expires"]:
            dt = data["expires"]

            # если пришло naive → считаем UTC
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)

            # сохраняем в UTC
            data["expires"] = dt.astimezone(timezone.utc)
