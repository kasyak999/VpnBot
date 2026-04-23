from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr
from app.schemas.vpn import VpnDB


class UserCreate(BaseModel):
    """Создание пользователя."""
    telegram_id: int
    username: Optional[str] = None
    password: str
    email: Optional[EmailStr] = None

    model_config = ConfigDict(extra='forbid')


class UserDB(BaseModel):
    id: int
    telegram_id: int
    email: Optional[EmailStr]
    username: Optional[str] = None


class UserToken(BaseModel):
    """Получение токена."""
    access_token: str
    token_type: str = 'bearer'


class UserInfo(BaseModel):
    """Информация о пользователе."""
    telegram_id: int
    demo: bool
    private_key: Optional[str]
    public_key: Optional[str]
    vpn: list[VpnDB]
