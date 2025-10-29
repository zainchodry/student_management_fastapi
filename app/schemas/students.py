from pydantic import BaseModel, EmailStr
from .users import UserOut
from datetime import datetime


class DepartmentCreate(BaseModel):
    name: str
    location: str


class DepartmentOut(DepartmentCreate):
    id: int

    class Config:
        from_attributes = True


class SkillCreate(BaseModel):
    name: str
    description: str


class SkillOut(SkillCreate):
    id: int

    class Config:
        from_attributes = True


class StudentCreate(BaseModel):
    firstname: str
    lastname: str
    email: EmailStr
    semester: int
    section: str
    phone: str
    department_id: int
    skill_id: int


class StudentOut(BaseModel):
    id: int
    firstname: str
    lastname: str
    email: EmailStr
    semester: int
    section: str
    phone: str
    joining_date: datetime | None = None
    department: DepartmentOut
    skill: SkillOut
    user: UserOut

    class Config:
        from_attributes = True
