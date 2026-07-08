import os
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path
from .endpoints import (
    systems_router, user_router, account_router, vpn_router
)
from app.core.config import settings


# current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = Path(__file__).resolve().parent.parent
templates_dir = os.path.join(parent_dir, "templates")
templates = Jinja2Templates(directory=templates_dir)

api_router = APIRouter(prefix='/api')
api_router.include_router(systems_router)
api_router.include_router(user_router)
api_router.include_router(account_router)
api_router.include_router(vpn_router)

main_router = APIRouter()
main_router.include_router(api_router)


# from starlette.exceptions import HTTPException as StarletteHTTPException


@main_router.get("/", response_class=HTMLResponse)
def main_html(request: Request):
    """Главная страница приветствия"""
    # raise StarletteHTTPException(status_code=403)

    return templates.TemplateResponse(
        request,
        name="index.html",
        context={
            "request": request,
            "app_title": settings.app_title,
            "description": settings.description
        }
    )
