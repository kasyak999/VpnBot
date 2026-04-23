from app.core.db import Base
from sqlalchemy import BigInteger
from sqlalchemy.orm import Mapped, mapped_column, relationship


class User(Base):
    """Модель пользователя."""
    telegram_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
        unique=True,
        comment='Телеграм id',
    )
    username: Mapped[str] = mapped_column(
        nullable=True,
        comment='Username',
    )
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
    demo: Mapped[bool] = mapped_column(
        default=True,
        comment='Доступ демо',
    )
    private_key: Mapped[str] = mapped_column(
        nullable=True,
        comment='Приватный ключ',
    )
    public_key: Mapped[str] = mapped_column(
        nullable=True,
        comment='Публичный ключ',
    )
    vpn: Mapped[list["Vpn"]] = relationship(
        "Vpn",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return f'{self.telegram_id}'
