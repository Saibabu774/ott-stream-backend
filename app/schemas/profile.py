from pydantic import BaseModel


class ProfileCreate(BaseModel):

    profile_name: str
    avatar: str | None = None
    language: str = "English"



class ProfileResponse(BaseModel):

    id: int
    user_id: int
    profile_name: str
    avatar: str
    language: str


    class Config:
        from_attributes = True