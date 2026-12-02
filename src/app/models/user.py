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
        comment='root',
    )
    hashed_password: Mapped[str] = mapped_column(
        nullable=True,
        comment='Хеш пароля',
    )
    demo: Mapped[bool] = mapped_column(
        default=True,
        comment='Доступ демо',
    )
    info: Mapped[str | None] = mapped_column(
        comment='Информация',
    )
    vpn: Mapped[list["Vpn"]] = relationship(  # noqa: F821
        "Vpn",
        back_populates="user",
        cascade="all, delete-orphan",
        order_by="Vpn.id"
    )

    def __repr__(self) -> str:
        return f'{self.telegram_id}'
