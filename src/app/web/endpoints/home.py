import os
from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.ext.asyncio import AsyncSession
from pathlib import Path

from app.core.config import settings
from app.services.user import decode_access_token
from app.crud import user_crud
from app.web.validators import check_access_token
from app.core.db import get_async_session


parent_dir = Path(__file__).resolve().parent.parent.parent
templates_dir = os.path.join(parent_dir, "templates")
TEMPLATES = Jinja2Templates(directory=templates_dir)

router = APIRouter()


async def get_user_info(request: Request, session: AsyncSession):
    """Получение информации о пользователе по токену из сессии."""
    result = None
    token = request.session.get('access_token')
    user_token = decode_access_token(token)
    if user_token is not None:
        telegram_id = check_access_token(user_token, request)
        result = await user_crud.get_telegram_id(telegram_id, session)
    return result


@router.get(
    "/",
    response_class=HTMLResponse,
    summary="Главная страница",
)
async def main_html(
    request: Request,
    session: AsyncSession = Depends(get_async_session),
):
    """Главная страница приветствия"""
    result = await get_user_info(request, session)
    return TEMPLATES.TemplateResponse(
        request,
        name="index.html",
        context={
            "request": request,
            "app_title": settings.app_title,
            "description": settings.description,
            "result": result if result is not None else None,
        }
    )


@router.get(
    "/how_to_connect",
    response_class=HTMLResponse,
    name="how_to_connect",
    summary="Как подключиться?",
)
async def main_info(
    request: Request,
    session: AsyncSession = Depends(get_async_session),
):
    """Описание подключения к сервису"""
    result = await get_user_info(request, session)
    return TEMPLATES.TemplateResponse(
        request,
        name="how_to_connect.html",
        context={
            "request": request,
            "app_title": settings.app_title,
            "description": settings.description,
            "result": result if result is not None else None,
        }
    )


@router.get(
    "/faq",
    response_class=HTMLResponse,
    name="faq",
    summary="Вопрос ответ",
)
async def main_faq(
    request: Request,
    session: AsyncSession = Depends(get_async_session),
):
    """Главная страница приветствия"""
    result = await get_user_info(request, session)
    return TEMPLATES.TemplateResponse(
        request,
        name="faq.html",
        context={
            "request": request,
            "app_title": settings.app_title,
            "description": settings.description,
            "result": result if result is not None else None,
        }
    )
