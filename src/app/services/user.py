from datetime import datetime, timedelta, timezone
from http import HTTPStatus

from fastapi import HTTPException
from fastapi.security import OAuth2PasswordBearer
from passlib.context import CryptContext
from jose import jwt, JWTError
from cryptography.hazmat.primitives.asymmetric import x25519
import base64

from app.core.config import settings


ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 15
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


def decode_access_token(token: str) -> int:
    """Декодировать JWT токен и получить данные."""
    try:
        payload = jwt.decode(token, settings.secret, algorithms=[ALGORITHM])
        return int(payload.get("sub"))
    except JWTError as exc:
        raise HTTPException(
            status_code=HTTPStatus.UNAUTHORIZED,
            detail="❌ Недействительный токен") from exc


def private_public_key():
    """ Генерация приватного и публичного ключа для WireGuard"""
    # приватный ключ
    private_key = x25519.X25519PrivateKey.generate()

    # байты
    private_bytes = private_key.private_bytes_raw()
    public_bytes = private_key.public_key().public_bytes_raw()

    # WireGuard использует base64
    private_key_b64 = base64.b64encode(private_bytes).decode()
    public_key_b64 = base64.b64encode(public_bytes).decode()

    return private_key_b64, public_key_b64
