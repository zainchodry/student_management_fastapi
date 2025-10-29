from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from app.models.students import Department, SkillLearning, Student
from app.models.users import User, RoleChoices
from app.schemas.students import (
    DepartmentCreate, DepartmentOut,
    SkillCreate, SkillOut,
    StudentCreate, StudentOut
)
from app.database import get_db
from app.utils.jwt_handler import get_current_user

router = APIRouter()


def check_admin(user: User):
    if user.role != RoleChoices.admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can perform this action"
        )


@router.post("/departments", response_model=DepartmentOut)
async def create_department(
    dept: DepartmentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    check_admin(current_user)
    new_dept = Department(**dept.dict())
    db.add(new_dept)
    await db.commit()
    await db.refresh(new_dept)
    return new_dept


@router.post("/skills", response_model=SkillOut)
async def create_skill(
    skill: SkillCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    check_admin(current_user)
    new_skill = SkillLearning(**skill.dict())
    db.add(new_skill)
    await db.commit()
    await db.refresh(new_skill)
    return new_skill


@router.get("/students", response_model=list[StudentOut])
async def get_students(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role in [RoleChoices.admin, RoleChoices.teacher]:
        result = await db.execute(
            select(Student).options(
                selectinload(Student.department),
                selectinload(Student.skill),
                selectinload(Student.user)
            )
        )
    else:
        result = await db.execute(
            select(Student).options(
                selectinload(Student.department),
                selectinload(Student.skill),
                selectinload(Student.user)
            ).filter(Student.user_id == current_user.id)
        )
    return result.scalars().all()


@router.post("/students", response_model=StudentOut)
async def create_student(
    student: StudentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # unique email check
    existing = await db.execute(select(Student).filter(Student.email == student.email))
    if existing.scalars().first():
        raise HTTPException(status_code=400, detail="Email already exists")

    # foreign key validations
    dept_check = await db.execute(select(Department).filter(Department.id == student.department_id))
    if not dept_check.scalar():
        raise HTTPException(status_code=404, detail="Department not found")

    skill_check = await db.execute(select(SkillLearning).filter(SkillLearning.id == student.skill_id))
    if not skill_check.scalar():
        raise HTTPException(status_code=404, detail="Skill not found")

    new_student = Student(**student.dict(), user_id=current_user.id)
    db.add(new_student)
    await db.commit()
    await db.refresh(new_student)

    result = await db.execute(
        select(Student)
        .options(
            selectinload(Student.department),
            selectinload(Student.skill),
            selectinload(Student.user)
        )
        .where(Student.id == new_student.id)
    )
    obj = result.scalars().first()
    return StudentOut.model_validate(obj)


@router.put("/students/{student_id}", response_model=StudentOut)
async def update_student(
    student_id: int,
    student: StudentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(select(Student).filter(Student.id == student_id))
    existing_student = result.scalars().first()
    if not existing_student:
        raise HTTPException(status_code=404, detail="Student not found")

    if existing_student.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Unauthorized")

    for key, value in student.dict().items():
        setattr(existing_student, key, value)

    db.add(existing_student)
    await db.commit()
    await db.refresh(existing_student)
    return existing_student


@router.delete("/students/{student_id}", response_model=StudentOut)
async def delete_student(
    student_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(select(Student).filter(Student.id == student_id))
    existing_student = result.scalars().first()
    if not existing_student:
        raise HTTPException(status_code=404, detail="Student not found")

    if existing_student.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Unauthorized")

    await db.delete(existing_student)
    await db.commit()
    return existing_student
