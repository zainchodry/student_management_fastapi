from fastapi import APIRouter, HTTPException, status, Depends
from app.models.users import User
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.users import *
from app.database import *
from sqlalchemy.future import select
from app.utils.jwt_handler import *


router = APIRouter()


@router.post("/login", response_model=Token)
async def login(user:UserCreate, db:AsyncSession = Depends(get_db)):
    db_user = await db.execute(select(User).filter(User.email == user.email))
    existing = db_user.scalars().first()
    if not existing or user.password != existing.password:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = "Invalid Email Or Password")
    
    token = access_token({"sub":existing.email})
    return {"access_token":token, "token_type":"bearer"}



@router.post("/register", response_model=UserOut)
async def register(user:UserCreate, db:AsyncSession = Depends(get_db)):
    db_user = await db.execute(select(User).filter(User.email == user.email))
    existing = db_user.scalars().first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = "Email ALready Exists")
    
    if len(user.password) < 8:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = "Password Must Be Greater Than 8 Digits")
    
    new_user = User(**user.dict())
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user


