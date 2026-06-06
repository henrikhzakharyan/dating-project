from sqlalchemy import BigInteger, String, Boolean, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from .base import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id:         Mapped[int]      = mapped_column(BigInteger, primary_key=True)
    username:   Mapped[str|None] = mapped_column(String(64), nullable=True)
    full_name:  Mapped[str]      = mapped_column(String(128))
    is_banned:  Mapped[bool]     = mapped_column(Boolean, default=False)
    created_at: Mapped[DateTime] = mapped_column(DateTime, server_default=func.now())
    