import sys
from typing import AsyncGenerator

from contextlib import asynccontextmanager
from fastapi import FastAPI
from loguru import logger

from app.core.config import settings
from app.api.routers import api_router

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
    # await add_admin()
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

#aqaq