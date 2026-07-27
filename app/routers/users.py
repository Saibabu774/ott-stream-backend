from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user

from app.models.user import User


router = APIRouter()



@router.get("/me")
def profile(
    current_user: User = Depends(get_current_user)
):

    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "role": current_user.role
    }



@router.get("/")
def users(
    db: Session = Depends(get_db)
):

    return db.query(User).all()