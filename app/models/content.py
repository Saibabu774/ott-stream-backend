from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from sqlalchemy.sql import func

from app.database import Base


class Content(Base):

    __tablename__ = "contents"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    title = Column(
        String(200),
        nullable=False
    )

    description = Column(
        Text
    )

    content_type = Column(
        String(50),
        nullable=False
    )
    # movie / series / music


    category = Column(
        String(100)
    )


    file_path = Column(
        String(255)
    )


    thumbnail = Column(
        String(255)
    )


    is_premium = Column(
        Boolean,
        default=False
    )


    created_at = Column(
        DateTime,
        server_default=func.now()
    )