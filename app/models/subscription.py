from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.database import Base


class Subscription(Base):

    __tablename__ = "subscriptions"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    plan_name = Column(
        String(100),
        nullable=False
    )

    price = Column(
        Float,
        nullable=False
    )

    duration = Column(
        String(50)
    )

    status = Column(
        String(50),
        default="active"
    )

    start_date = Column(
        DateTime,
        server_default=func.now()
    )

    expiry_date = Column(
        DateTime
    )