from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.database import Base


class WatchHistory(Base):

    __tablename__ = "watch_history"


    id = Column(
        Integer,
        primary_key=True
    )


    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )


    content_id = Column(
        Integer,
        ForeignKey("contents.id")
    )


    progress = Column(
        String(50),
        default="0%"
    )


    watched_at = Column(
        DateTime,
        server_default=func.now()
    )