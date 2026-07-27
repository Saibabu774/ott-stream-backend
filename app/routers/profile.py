from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user

from app.models.profile import Profile


router = APIRouter()



@router.post("/")
def create_profile(
    profile_name:str,
    db:Session=Depends(get_db),
    user=Depends(get_current_user)
):

    profile=Profile(
        user_id=user.id,
        profile_name=profile_name
    )

    db.add(profile)
    db.commit()

    return profile



@router.get("/")
def profiles(
    db:Session=Depends(get_db),
    user=Depends(get_current_user)
):

    return db.query(Profile).filter(
        Profile.user_id==user.id
    ).all()