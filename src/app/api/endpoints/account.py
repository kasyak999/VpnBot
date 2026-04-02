from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.user import oauth2_scheme
from app.services.user import decode_access_token
from app.core.db import get_async_session


router = APIRouter(prefix='/account', tags=['Личный кабинет'])


@router.get("/test")
async def test(
    # token: str = Depends(oauth2_scheme),
    token: str,
    session: AsyncSession = Depends(get_async_session),
):
    payload = decode_access_token(token)
    print(payload)
    return {"token": token}
