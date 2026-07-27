from sqlalchemy.orm import Session

from app.models.api_key import APIKey
from app.security.api_key import generate_api_key



def create_api_key(
    db: Session,
    user_id
):

    key = APIKey(
        user_id=user_id,
        key=generate_api_key()
    )


    db.add(key)
    db.commit()
    db.refresh(key)


    return key