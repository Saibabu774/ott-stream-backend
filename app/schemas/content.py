from pydantic import BaseModel
from datetime import datetime


class ContentCreate(BaseModel):

    title: str
    description: str | None = None
    content_type: str
    category: str
    is_premium: bool = False



class ContentResponse(BaseModel):

    id: int
    title: str
    description: str
    content_type: str
    category: str
    file_path: str
    thumbnail: str
    is_premium: bool
    created_at: datetime


    class Config:
        from_attributes = True