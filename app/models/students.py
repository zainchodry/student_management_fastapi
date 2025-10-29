from app.database import Base
from sqlalchemy import Column, String, Integer, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    location = Column(String, nullable=False)

    students = relationship("Student", back_populates="department")


class SkillLearning(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True)  # fixed: added primary_key
    name = Column(String, nullable=False)
    description = Column(String, nullable=False)

    students = relationship("Student", back_populates="skill")


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    firstname = Column(String, nullable=False)
    lastname = Column(String, nullable=False)
    email = Column(String, nullable=False)
    semester = Column(Integer, nullable=False)
    section = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    joining_date = Column(DateTime, default=datetime.utcnow)

    department_id = Column(Integer, ForeignKey("departments.id"))
    skill_id = Column(Integer, ForeignKey("skills.id"))
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)  # one user per student

    user = relationship("User", back_populates="student")
    department = relationship("Department", back_populates="students")
    skill = relationship("SkillLearning", back_populates="students")
