from fastapi import APIRouter
from .endpoints import systems_router, user_router


api_router = APIRouter(prefix='/api/v1')
api_router.include_router(systems_router)
api_router.include_router(user_router)
