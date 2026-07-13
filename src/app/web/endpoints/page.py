import os
from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from pathlib import Path
from app.core.config import settings
from starlette.exceptions import HTTPException as StarletteHTTPException
from app.web.endpoints import TEMPLATES
from app.services.user import decode_access_token
from app.crud import user_crud
from app.core.db import get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from app.web.validators import check_access_token


router = APIRouter()


@router.get("/me", response_class=HTMLResponse, name="auth_me")
async def main_html(
    request: Request,
    session: AsyncSession = Depends(get_async_session)
):
    """Главная страница приветствия"""
    token = request.session.get('access_token')
    user_token = decode_access_token(token)
    telegram_id = check_access_token(user_token)
    result = await user_crud.get_telegram_id(telegram_id, session)
    print(result)

    return TEMPLATES.TemplateResponse(
        request,
        name="me.html",
        context={
            "request": request,
            "app_title": 'Личный кабинет',
            "description": settings.description
        }
    )
