from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer
from fastapi import HTTPException
from http import HTTPStatus

from app.core.config import settings


ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/users/login")


def hash_password(password: str) -> str:
    """Хешировать пароль с помощью argon2"""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Проверить пароль на соответствие хешу"""
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict) -> str:
    """Создать JWT токен с данными и временем истечения"""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.secret, algorithm=ALGORITHM)
    return encoded_jwt


def access_token(username: str) -> dict:
    """Получение токена для пользователя"""
    return {
        "access_token": create_access_token(data={"sub": username}),
    }


# def get_current_user(
#     token: HTTPAuthorizationCredentials = Depends(security)
# ) -> int:
#     """Получение текущего пользователя по токену."""
#     try:
#         payload = jwt.decode(
#             token.credentials, settings.secret, algorithms=[ALGORITHM])
#         return int(payload.get("sub"))
#     except JWTError as exc:
#         raise HTTPException(
#             status_code=HTTPStatus.UNAUTHORIZED,
#             detail="Недействительный токен") from exc

def decode_access_token(token: str) -> dict:
    """Декодировать JWT токен и получить данные."""
    try:
        payload = jwt.decode(token, settings.secret, algorithms=[ALGORITHM])
        return payload.get("sub")
    except JWTError as exc:
        raise HTTPException(
            status_code=HTTPStatus.UNAUTHORIZED,
            detail="Недействительный токен") from exc
