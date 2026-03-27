from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr


class UserCreate(BaseModel):
    """Создание пользователя."""
    email: EmailStr
    password: Optional[str] = None

    model_config = ConfigDict(extra='forbid')


class UserDB(BaseModel):
    id: int
    email: EmailStr
