from datetime import datetime, timedelta, timezone

from sqlalchemy import DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import INET
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.db import Base


class Vpn(Base):
    """Модель для хранения информации о пользователях VPN"""
    expires: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc).replace(
            microsecond=0) + timedelta(days=7),
        nullable=False,
        comment='Дата окончания',
    )
    user_id: Mapped[int] = mapped_column(
        ForeignKey("user.id", ondelete="CASCADE"),
        nullable=False,
        comment='id пользователя',
    )
    ip: Mapped[str] = mapped_column(
        INET,
        nullable=False,
        comment='IP',
        unique=True,
    )
    private_key: Mapped[str] = mapped_column(
        nullable=True,
        comment='Приватный ключ',
    )
    public_key: Mapped[str] = mapped_column(
        nullable=True,
        comment='Публичный ключ',
    )

    user: Mapped["User"] = relationship(  # noqa: F821
        "User", back_populates="vpn")

    def __repr__(self) -> str:
        return f'{self.ip}'
