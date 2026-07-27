from sqlalchemy.orm import Session

from app.models.content import Content



def create_content(
    db: Session,
    content
):

    data = Content(
        title=content.title,
        description=content.description,
        content_type=content.content_type,
        category=content.category,
        is_premium=content.is_premium
    )


    db.add(data)
    db.commit()
    db.refresh(data)

    return data



def get_all_content(
    db: Session
):

    return db.query(Content).all()