import os
import aiohttp
from dotenv import load_dotenv


load_dotenv()
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
DOMEN = 'http://127.0.0.1:8000' if DEBUG else 'http://backend:7000'


class ApiService:

    @classmethod
    async def get_user_account(cls, token: str):
        """Личный кабинет пользователя."""
        url = f"{DOMEN}/api/account/me"
        headers = {"Authorization": f"Bearer {token}"}
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as response:
                try:
                    data = await response.json()
                except Exception:
                    data = {"detail": await response.text()}
                return response.status, data

    @classmethod
    async def add_vpn(cls, token: str):
        """ Получить VPN для пользователя. """
        url = f"{DOMEN}/api/account/add"
        headers = {"Authorization": f"Bearer {token}"}
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers) as response:
                try:
                    data = await response.json()
                except Exception:
                    data = {"detail": await response.text()}
                return response.status, data

    @classmethod
    async def get_token(cls, telegram_id: int, password: str):
        """ Получение токена пользователя. """
        url = f"{DOMEN}/api/users/login"
        async with aiohttp.ClientSession() as session:
            async with session.post(url, data={
                "username": telegram_id,
                "password": password}
            ) as response:
                try:
                    data = await response.json()
                except Exception:
                    data = {"detail": await response.text()}
                return response.status, data

    @classmethod
    async def registration(
        cls, telegram_id: int, password: str,
        username: str | None = None,
    ):
        """ Регистрация нового пользователя. """
        url = f"{DOMEN}/api/users/register"
        async with aiohttp.ClientSession() as session:
            async with session.post(url, json={
                "telegram_id": telegram_id,
                "password": password,
                "username": username}
            ) as response:
                try:
                    data = await response.json()
                except Exception:
                    data = {"detail": await response.text()}
                return response.status, data

    @classmethod
    async def generate_config(cls, token: str):
        """ Генерация файла настроек для пользователя. """
        filename = None
        url = f"{DOMEN}/api/account/file_config"
        headers = {"Authorization": f"Bearer {token}"}
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers) as response:
                try:
                    data = await response.read()   # <-- bytes
                    filename = response.content_disposition.filename
                except Exception:
                    data = {"detail": await response.text()}
                return response.status, data, filename

    @classmethod
    async def get_new_passowrd(cls, password: str, token: str):
        """Сменить пароль пользователя."""
        url = f"{DOMEN}/api/account/new_password"
        headers = {"Authorization": f"Bearer {token}"}
        async with aiohttp.ClientSession() as session:
            async with session.patch(
                url,
                headers=headers,
                json={"hashed_password": password}
            ) as response:
                try:
                    data = await response.json()
                except Exception:
                    data = {"detail": await response.text()}
                return response.status, data
