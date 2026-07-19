from typing import Optional

from pydantic import BaseModel, ConfigDict, field_validator
from app.schemas.vpn import VpnDB


class UserCreate(BaseModel):
    """Создание пользователя."""
    telegram_id: int
    username: Optional[str] = None
    password: str

    model_config = ConfigDict(extra='forbid')


class UserDB(BaseModel):
    id: int
    telegram_id: int
    username: Optional[str] = None


class UserToken(BaseModel):
    """Получение токена."""
    access_token: str
    token_type: str = 'bearer'


class UserInfo(BaseModel):
    """Информация о пользователе."""
    telegram_id: int
    demo: bool
    vpn: list[VpnDB]


class UserUpdate(BaseModel):
    """Обновление пользователя."""
    hashed_password: str

    @field_validator("hashed_password")
    @classmethod
    def validate_hashed_password(cls, value: str) -> str:
        if len(value) < 6:
            raise ValueError(
                "Пароль должен содержать не менее 6 символов."
            )
        return value
