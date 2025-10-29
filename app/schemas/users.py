from pydantic import BaseModel, EmailStr
import enum


class RoleChoices(str, enum.Enum):
    teacher = "teacher"
    student = "student"
    admin = "admin"


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: RoleChoices = RoleChoices.student


class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: RoleChoices

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
