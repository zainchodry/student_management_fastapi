from app.database import Base
from sqlalchemy import Column, String, Integer, ForeignKey, Enum
import enum
from sqlalchemy.orm import relationship


class RoleChoices(str, enum.Enum):
    teacher = "teacher"
    student = "student"
    admin = "admin"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=False)
    role = Column(Enum(RoleChoices), default=RoleChoices.student)

    # One-to-one relationship (assuming each user has one student record)
    student = relationship("Student", back_populates="user", uselist=False)
