from http import HTTPStatus
from starlette.exceptions import HTTPException as StarletteHTTPException


def check_access_token(
    token: int | None,
) -> int:
    """Проверка наличия токена"""
    if token is None:
        raise StarletteHTTPException(
            status_code=HTTPStatus.FORBIDDEN,
            detail="У вас нет разрешения для просмотра этой страницы.")
    return token
