from fastapi import APIRouter
from .endpoints import home_router, page_router, auth_router


web_router = APIRouter()
web_router.include_router(home_router)
web_router.include_router(page_router)
web_router.include_router(auth_router)
