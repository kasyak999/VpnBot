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
            detail="telegram_id должен быть числом")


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


def check_telegram_id(result: User | None) -> None:
    """Проверка наличия telegram_id в базе данных"""
    if result is not None:
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail=(
                'Пользователь с таким telegram_id: '
                f'{result.telegram_id} уже существует')
        )


def check_vpn(result: User) -> None:
    """Проверка наличия vpn для пользователя"""
    if result.vpn and not result.is_superuser:
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail=(
                '🔑 Доступ уже активен')
        )


def check_demo(demo: bool):
    """Проверка тестового периуда"""
    if not demo:
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST,
            detail=(
                "⚠️ Пробный период завершён\n\n"
                "📌 Доступ к сервису приостановлен\n\n"
                "💳 Чтобы продолжить использование, оформите подписку")
        )


def check_admin(admin: bool) -> None:
    """Проверка наличия прав администратора"""
    if not admin:
        raise HTTPException(
            status_code=HTTPStatus.FORBIDDEN,
            detail="У вас нет прав доступа к этому ресурсу")
