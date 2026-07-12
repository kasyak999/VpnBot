from fastapi import APIRouter, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.web.endpoints import TEMPLATES
from app.core.db import get_async_session
from app.services.user import access_token
from app.crud import user_crud


router = APIRouter()


# @router.get("/auth", response_class=HTMLResponse)
# def main_html(request: Request):
#     """Главная страница приветствия"""
#     # raise StarletteHTTPException(status_code=403)

#     return TEMPLATES.TemplateResponse(
#         request,
#         name="auth.html",
#         context={
#             "request": request,
#             "app_title": 'Авторизация',
#             "description": settings.description
#         }
#     )


@router.get("/auth", response_class=HTMLResponse)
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

    # request.session.update(access_token(user.telegram_id))
    # return RedirectResponse("/", status_code=303)


@router.post("/auth", name="auth_login")
async def auth_login(
    request: Request,
    telegram_id: int = Form(None),
    password: str = Form(None),
    session: AsyncSession = Depends(get_async_session),
):
    error_telegram_id = "Не указан телеграмм ID" if not telegram_id else None
    error_password = "Не указан пароль" if not password else None

    if telegram_id:
        result = await user_crud.get_telegram_id(telegram_id, session)
        if not result:
            error_telegram_id = "Пользователь не найден"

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
