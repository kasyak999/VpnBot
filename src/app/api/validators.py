from fastapi import HTTPException
from http import HTTPStatus
from app.models import User
from app.services.user import verify_password


def check_username(telegram_id: str) -> int:
    """Проверка, что telegram_id является числом"""
    try:
        return int(telegram_id)
    except ValueError:
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail="telegram_id должен быть числом"
        )


def check_password(result: User | None, password: str) -> None:
    """Проверка пароля"""
    if result is None:
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail="Пользователь не зарегистрирован")
    if not verify_password(password, result.hashed_password):
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail="Неверные учетные данные")
