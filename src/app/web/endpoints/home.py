import os
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path
from app.core.config import settings
# from starlette.exceptions import HTTPException as StarletteHTTPException


parent_dir = Path(__file__).resolve().parent.parent.parent
templates_dir = os.path.join(parent_dir, "templates")
TEMPLATES = Jinja2Templates(directory=templates_dir)

router = APIRouter()


@router.get("/", response_class=HTMLResponse)
def main_html(request: Request):
    """Главная страница приветствия"""
    # raise StarletteHTTPException(status_code=403)

    return TEMPLATES.TemplateResponse(
        request,
        name="index.html",
        context={
            "request": request,
            "app_title": settings.app_title,
            "description": settings.description
        }
    )
