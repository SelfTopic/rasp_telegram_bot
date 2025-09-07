from sqlalchemy import BigInteger, func
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from .base import BaseModel 

class Chat(BaseModel):

    __tablename__ = "chats"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True    
    )

    telegram_id: Mapped[int] = mapped_column(
        BigInteger,
        unique=True
    )

    group_name: Mapped[str] = mapped_column(
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        nullable=False,
        server_default=func.now()    
    )