import os
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from pathlib import Path
from app.core.config import settings
# from starlette.exceptions import HTTPException as StarletteHTTPException
from app.web.endpoints import TEMPLATES


router = APIRouter()


@router.get("/me", response_class=HTMLResponse)
def main_html(request: Request):
    """Главная страница приветствия"""
    # raise StarletteHTTPException(status_code=403)

    return TEMPLATES.TemplateResponse(
        request,
        name="me.html",
        context={
            "request": request,
            "app_title": 'Личный кабинет',
            "description": settings.description
        }
    )
