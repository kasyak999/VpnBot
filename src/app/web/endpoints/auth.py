from fastapi import APIRouter, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.web.endpoints import TEMPLATES
from app.core.db import get_async_session
from app.services.user import access_token
from app.crud import user_crud
from app.services.user import access_token, verify_password
from http import HTTPStatus


router = APIRouter()


def render_auth_page(
    request: Request,
    telegram_id: int,
    error_telegram_id: str | None = None,
    error_password: str | None = None,
):
    """Функция для формирования ответа с шаблоном"""
    return TEMPLATES.TemplateResponse(
        request,
        name="auth.html",
        context={
            "request": request,
            "app_title": "Авторизация",
            "error_telegram_id": error_telegram_id,
            "error_password": error_password,
            "telegram_id": telegram_id,
        }
    )


@router.get(
    "/auth",
    response_class=HTMLResponse,
    name="auth_input",
    summary="Авторизация пользователя",
)
async def auth_page(
    request: Request,
):
    """Авторизация пользователя"""
    return TEMPLATES.TemplateResponse(
        request,
        name="auth.html",
        context={
            "request": request,
            "app_title": 'Авторизация',
        }
    )


@router.post(
    "/auth",
    name="auth_login",
    summary="Обработка формы авторизации.",
)
async def auth_login(
    request: Request,
    telegram_id: int = Form(None),
    password: str = Form(None),
    session: AsyncSession = Depends(get_async_session),
):
    """Обработка формы авторизации"""
    if telegram_id is None:
        return render_auth_page(
            request,
            telegram_id=telegram_id,
            error_telegram_id="Не указан Telegram ID",)

    if password is None:
        return render_auth_page(
            request,
            telegram_id=telegram_id,
            error_password="Не указан пароль")

    user = await user_crud.get_telegram_id(telegram_id, session)

    if user is None:
        return render_auth_page(
            request,
            telegram_id=telegram_id,
            error_telegram_id="Пользователь не зарегистрирован")

    if not verify_password(password, user.hashed_password):
        return render_auth_page(
            request,
            telegram_id=telegram_id,
            error_password="Неверный пароль")

    request.session.update(access_token(str(user.telegram_id)))
    return RedirectResponse(
        request.url_for("auth_me"),
        status_code=HTTPStatus.SEE_OTHER)


@router.get(
    "/logout",
    name="auth_logout",
    summary="Выход из учетной записи.",
)
async def auth_logout(
    request: Request,
):
    """Выход пользователя"""
    request.session.clear()
    return RedirectResponse(
        request.url_for("auth_input"),
        status_code=HTTPStatus.SEE_OTHER)
