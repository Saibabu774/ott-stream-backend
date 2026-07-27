from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user

from app.services.api_key_service import create_api_key


router = APIRouter()



@router.post("/generate")
def generate_key(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    key = create_api_key(
        db,
        user.id
    )


    return {
        "api_key": key.key
    }