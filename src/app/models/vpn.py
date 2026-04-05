from app.core.db import Base
from sqlalchemy import DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime, timedelta


class Vpn(Base):
    """Модель для хранения информации о пользователях VPN"""
    expires: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now().replace(
            microsecond=0) + timedelta(days=7),
        nullable=False,
        comment='Дата окончания',
    )
    user_id: Mapped[int] = mapped_column(
        ForeignKey("user.id", ondelete="CASCADE"),
        nullable=False,
        comment='id пользователя',
    )

    user: Mapped["User"] = relationship("User", back_populates="vpn")

    def __repr__(self) -> str:
        return f'{self.expires}'
