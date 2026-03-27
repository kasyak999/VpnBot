from app.core.db import Base
from sqlalchemy.orm import Mapped, mapped_column


class User(Base):
    """Модель пользователя."""

    is_superuser: Mapped[bool] = mapped_column(
        default=False,
        comment='Статус суперпользователя',
    )
    hashed_password: Mapped[str] = mapped_column(
        nullable=True,
        comment='Хеш пароля',
    )
    email: Mapped[str] = mapped_column(
        nullable=True,
        comment='Email пользователя',
    )

    def __repr__(self) -> str:
        return f'{self.email}'
