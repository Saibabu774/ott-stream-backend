from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user

from app.models.subscription import Subscription


router = APIRouter()



@router.get("/plans")
def plans():

    return [
        {
            "name":"Basic",
            "price":5,
            "duration":"1 Month"
        },
        {
            "name":"Premium",
            "price":15,
            "duration":"1 Month"
        }
    ]



@router.get("/my")
def my_subscription(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    return db.query(
        Subscription
    ).filter(
        Subscription.user_id==user.id
    ).all()