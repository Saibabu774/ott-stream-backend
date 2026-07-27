from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func

from app.database import Base


class APIKey(Base):

    __tablename__ = "api_keys"


    id = Column(
        Integer,
        primary_key=True
    )


    user_id = Column(
        Integer
    )


    key = Column(
        String(255),
        unique=True
    )


    is_active = Column(
        Boolean,
        default=True
    )


    created_at = Column(
        DateTime,
        server_default=func.now()
    )