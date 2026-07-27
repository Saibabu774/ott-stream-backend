from pydantic import BaseModel
from datetime import datetime


class SubscriptionCreate(BaseModel):

    plan_name: str
    price: float
    duration: str



class SubscriptionResponse(BaseModel):

    id: int
    user_id: int
    plan_name: str
    price: float
    duration: str
    status: str
    start_date: datetime
    expiry_date: datetime | None


    class Config:
        from_attributes = True