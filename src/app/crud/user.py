from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models import User
from app.crud.base_crud import CRUDBase


class UserCrud(CRUDBase):
    """CRUD операции для модели User."""

    async def get_telegram_id(
        self,
        telegram_id: int,
        session: AsyncSession,
    ):
        """Получить пользователя по telegram_id"""
        result = await session.execute(
            select(User)
            .options(selectinload(User.vpn))
            .where(User.telegram_id == telegram_id))
        return result.scalar_one_or_none()


user_crud = UserCrud(User)
