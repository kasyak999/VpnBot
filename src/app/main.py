import sys
from typing import AsyncGenerator

from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from loguru import logger
from sqladmin import Admin
from starlette.middleware.base import BaseHTTPMiddleware

from app.api.routers import api_router
from app.core.config import settings
from app.core.db import engine
from app.core.admin import UserAdmin, AdminAuth, VpnAdmin
from app.core.init_db import add_admin


logger.remove()
logger.add(
    sys.stdout,
    format='{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}',
    level='INFO',
)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Контекстный менеджер для инициализации приложения."""
    logger.info('Запуск приложения')
    await add_admin()
    yield
    logger.info('Завершение работы приложения')


app = FastAPI(
    title=settings.app_title,
    description=settings.description,
    version=settings.version,
    lifespan=lifespan,
    redoc_url=None,
)
app.include_router(api_router)


class SQLAdminForceHTTPSMiddleware(BaseHTTPMiddleware):
    """Промежуточное ПО для принудительного использования HTTPS в SQLAdmin."""
    async def dispatch(self, request: Request, call_next):
        if request.url.path.startswith("/admin"):  # путь админки
            request.scope["scheme"] = "https"
        return await call_next(request)


if not settings.debug:
    app.add_middleware(SQLAdminForceHTTPSMiddleware)

admin = Admin(app, engine, authentication_backend=AdminAuth(
    secret_key=settings.secret))
admin.add_view(UserAdmin)
admin.add_view(VpnAdmin)
