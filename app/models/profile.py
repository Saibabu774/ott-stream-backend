from sqlalchemy import Column, Integer, String, ForeignKey

from app.database import Base


class Profile(Base):

    __tablename__ = "profiles"


    id = Column(
        Integer,
        primary_key=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    profile_name = Column(
        String(100)
    )

    avatar = Column(
        String(255)
    )

    language = Column(
        String(50),
        default="English"
    )