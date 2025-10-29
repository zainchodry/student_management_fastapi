# 🎓 Student Management System - FastAPI

## 🚀 Overview
The **Student Management System** is a FastAPI-based project designed to manage students, departments, skills, and users (Admin, Teacher, Student).  
It supports role-based access control, JWT authentication, and asynchronous database operations using SQLAlchemy with SQLite.

---

## 🧱 Project Structure

```
student_management_fastapi/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── config.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── users.py
│   │   ├── students.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── users.py
│   │   ├── students.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── students.py
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── jwt_handler.py
│   └── __pycache__/
│
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/student_management_fastapi.git
cd student_management_fastapi
```

### 2️⃣ Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # For Linux/Mac
venv\Scripts\activate   # For Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables
Create a `.env` file in the project root:
```
SQLALCHEMY_DATABASE_URI=sqlite+aiosqlite://./student.db
SECRET_KEY=mysecretkey
ALGORITHM=HS256
```

### 5️⃣ Run Migrations (if any)
```bash
python3 app/main.py
```

---

## 🧩 API Routes

### 🔐 Authentication
| Method | Endpoint | Description |
|--------|-----------|--------------|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Login and get JWT token |

### 🎓 Students & Admin
| Method | Endpoint | Description |
|--------|-----------|-------------|
| POST | `/students/departments` | Create Department (Admin only) |
| POST | `/students/skills` | Create Skill (Admin only) |
| GET | `/students/students` | Get all students (Admin/Teacher) |
| POST | `/students/students` | Create Student |
| PUT | `/students/students` | Update Student |
| DELETE | `/students/students` | Delete Student |

---

## 🔑 Role Permissions
| Role | Access |
|------|---------|
| Admin | Full access to all routes |
| Teacher | Read access to students |
| Student | Can view and update their own record |

---

## 🧠 Technologies Used
- **FastAPI** - Web framework
- **SQLAlchemy (async)** - ORM for database
- **SQLite** - Lightweight database
- **JWT** - Authentication
- **Pydantic** - Data validation

---

## 🧪 Run the Application
```bash
uvicorn app.main:app --reload
```
Access the app at **http://127.0.0.1:8000**  
Swagger Docs: **http://127.0.0.1:8000/docs**

---

## 📜 License
This project is licensed under the MIT License.

---

## 👨‍💻 Author
**Zain Choudry (enigmatix)**  
📧 Email: razzaqzain546@gmail.com  
💼 GitHub: [https://github.com/zainchodry](https://github.com/zainchodry)