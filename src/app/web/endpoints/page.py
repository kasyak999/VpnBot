from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.web.endpoints import TEMPLATES
from app.services.user import decode_access_token
from app.crud import user_crud
from app.core.db import get_async_session
from app.web.validators import check_access_token
from app.api.endpoints.account import file_config


router = APIRouter()


@router.get(
    "/me",
    response_class=HTMLResponse,
    name="auth_me",
    summary="Личный кабинет",
)
async def main_me(
    request: Request,
    session: AsyncSession = Depends(get_async_session)
):
    """Личный кабинет"""
    token = request.session.get('access_token')
    user_token = decode_access_token(token)
    telegram_id = check_access_token(user_token, request)
    result = await user_crud.get_telegram_id(telegram_id, session)

    return TEMPLATES.TemplateResponse(
        request,
        name="me.html",
        context={
            "request": request,
            "app_title": 'Личный кабинет',
            "description": settings.description,
            "result": result,
        }
    )


@router.get(
    "/file_config",
    response_class=HTMLResponse,
    name="file_config_html",
    summary="Создание конфигурационного файла настроек",
)
async def file_config_html(
    request: Request,
    session: AsyncSession = Depends(get_async_session)
):
    """Создание конфигурационного файла для пользователя."""
    token = request.session.get('access_token')
    return await file_config(token, session)
