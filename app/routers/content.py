from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.content import (
    ContentCreate,
    ContentResponse
)

from app.services.content_service import (
    create_content,
    get_all_content
)


router = APIRouter()



@router.post(
    "/",
    response_model=ContentResponse
)
def add_content(
    content: ContentCreate,
    db: Session = Depends(get_db)
):

    return create_content(
        db,
        content
    )



@router.get("/")
def contents(
    db: Session = Depends(get_db)
):

    return get_all_content(db)