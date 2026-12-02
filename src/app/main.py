import sys
from typing import AsyncGenerator

from contextlib import asynccontextmanager
from fastapi import FastAPI, staticfiles
from loguru import logger
from sqladmin import Admin
from starlette.middleware.sessions import SessionMiddleware

from app.api.routers import api_router
from app.web.routers import web_router
from app.core.config import settings
from app.core.db import engine
from app.core.admin import UserAdmin, AdminAuth, VpnAdmin
from app.core.init_db import add_admin
from app.core.exceptions import register_exception_handlers
# from app.web.endpoints import templates_dir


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
app.include_router(web_router)
app.mount(
    "/static",
    staticfiles.StaticFiles(directory="static"),
    name="static",
)
app.add_middleware(
    SessionMiddleware,
    secret_key=settings.secret,
)

admin = Admin(
    app,
    engine,
    authentication_backend=AdminAuth(secret_key=settings.secret),
    # templates_dir=templates_dir,
    title=settings.app_title,
)
admin.add_view(UserAdmin)
admin.add_view(VpnAdmin)

# Подключение обработчиков ошибок
register_exception_handlers(app)
