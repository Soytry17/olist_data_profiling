from pydantic import BaseModel
class User(BaseModel):
    createdAt: str
    name: str
    avatar: str
    phone: str
    place_of_birth: str
    dob: str
    id: str