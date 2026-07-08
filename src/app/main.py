import sys
from typing import AsyncGenerator

from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, staticfiles
from loguru import logger
from sqladmin import Admin
from starlette.middleware.base import BaseHTTPMiddleware

from app.api.routers import main_router
from app.core.config import settings
from app.core.db import engine
from app.core.admin import UserAdmin, AdminAuth, VpnAdmin
from app.core.init_db import add_admin
from app.api.exceptions import register_exception_handlers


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


class SQLAdminForceHTTPSMiddleware(BaseHTTPMiddleware):
    """Промежуточное ПО для принудительного использования HTTPS в SQLAdmin."""
    async def dispatch(self, request: Request, call_next):
        if request.url.path.startswith("/admin"):  # путь админки
            request.scope["scheme"] = "https"
        return await call_next(request)


app = FastAPI(
    title=settings.app_title,
    description=settings.description,
    version=settings.version,
    lifespan=lifespan,
    redoc_url=None,
)
app.include_router(main_router)
app.mount(
    "/static",
    staticfiles.StaticFiles(directory="static"),
    name="static",
)

if not settings.debug:
    app.add_middleware(SQLAdminForceHTTPSMiddleware)

admin = Admin(
    app, engine, authentication_backend=AdminAuth(secret_key=settings.secret))
admin.add_view(UserAdmin)
admin.add_view(VpnAdmin)

# Подключение обработчиков ошибок
register_exception_handlers(app)
