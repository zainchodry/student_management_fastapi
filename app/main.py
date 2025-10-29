from fastapi import FastAPI
from app.routes import auth, students
from app.database import engine, Base


app = FastAPI(title="Employee Management System")

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)



app.include_router(auth.router)
app.include_router(students.router)


