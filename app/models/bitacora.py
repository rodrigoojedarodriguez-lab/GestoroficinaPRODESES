from datetime import datetime, timezone

from sqlalchemy import Boolean, DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Bitacora(Base):
    __tablename__ = "bitacoras"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nombre_cliente: Mapped[str] = mapped_column(String(150), nullable=False, index=True)
    bitacora: Mapped[str] = mapped_column(String(150), nullable=False)
    clave_proyecto: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    estado: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
