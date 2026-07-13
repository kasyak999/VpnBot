from http import HTTPStatus
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi import Request


def check_access_token(
    token: int | None,
    request: Request
) -> int:
    """Проверка наличия токена"""
    if token is None:
        request.session.clear()
        raise StarletteHTTPException(
            status_code=HTTPStatus.FORBIDDEN,
            detail="У вас нет разрешения для просмотра этой страницы.")
    return token
