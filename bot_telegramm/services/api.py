import aiohttp


class ApiService:
    # domen = 'http://127.0.0.1:8000'
    domen = 'http://backend:7000'

    @classmethod
    async def get_user_account(cls, token: int):
        """Личный кабинет пользователя."""
        url = f"{cls.domen}/api/account/me"
        headers = {"Authorization": f"Bearer {token}"}
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as response:
                try:
                    data = await response.json()
                except Exception:
                    data = {"detail": await response.text()}
                return response.status, data

    @classmethod
    async def add_vpn(cls, token: int):
        """ Получить VPN для пользователя. """
        url = f"{cls.domen}/api/vpn/add"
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
        url = f"{cls.domen}/api/users/login"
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
        url = f"{cls.domen}/api/users/register"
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
