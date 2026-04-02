from fastapi import APIRouter, Depends

from app.services.user import oauth2_scheme


router = APIRouter(prefix='/account', tags=['Личный кабинет'])


@router.get("/test")
async def test(token: str = Depends(oauth2_scheme)):
    return {"token": token}
