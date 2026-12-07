from pydantic import BaseModel
from datetime import date
from mysite.database.models import UserRole


class UserInputSchema(BaseModel):
    username: str
    phone_number: str
    password: str
    role: UserRole = UserRole.client

class UserOutSchema(BaseModel):
    id: int
    username: str
    phone_number: str
    role: UserRole
    registered_date: date

class UserLoginSchema(BaseModel):
    username: str
    password: str
