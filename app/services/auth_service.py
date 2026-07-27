from sqlalchemy.orm import Session

from app.models.user import User
from app.security.password import (
    hash_password,
    verify_password
)


def create_user(
    db: Session,
    user_data
):

    user = User(
        username=user_data.username,
        email=user_data.email,
        password=hash_password(
            user_data.password
        )
    )


    db.add(user)
    db.commit()
    db.refresh(user)

    return user



def authenticate_user(
    db: Session,
    email,
    password
):

    user = db.query(User).filter(
        User.email == email
    ).first()


    if not user:
        return None


    if not verify_password(
        password,
        user.password
    ):
        return None


    return user