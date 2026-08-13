from pydantic import BaseModel, EmailStr, Field
from app.modules.users.enums import UserRole


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: UserRole = Field(
        examples=["employee"]
    )