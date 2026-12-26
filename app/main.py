'''
from fastapi import FastAPI, HTTPException

# Create FastAPI application
app = FastAPI(
    title="Student Management System",
    description="API for managing student records",
    version="1.0.0"
)

# Temporary storage
students = []


# --------------------------------
# 1. HOME API
# --------------------------------

@app.get("/")
def home():

    return {
        "message": "Welcome to Student Management System",
        "status": "Running successfully"
    }


# --------------------------------
# 2. ABOUT API
# --------------------------------

@app.get("/about")
def about():

    return {
        "project": "Student Management System",
        "technology": "Python and FastAPI",
        "purpose": "Manage student records"
    }


# --------------------------------
# 3. ADD STUDENT API
# --------------------------------

@app.post("/students")
def add_student(student: dict):

    # Generate student ID
    new_id = max(
        [s["id"] for s in students],
        default=0
    ) + 1

    # Add ID to student data
    student["id"] = new_id

    # Store student
    students.append(student)

    return {
        "message": "Student added successfully",
        "student": student
    }


# --------------------------------
# 4. VIEW ALL STUDENTS API
# --------------------------------

@app.get("/students")
def get_students():

    return {
        "total_students": len(students),
        "students": students
    }


# --------------------------------
# 5. VIEW STUDENT BY ID API
# --------------------------------

@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:

        if student["id"] == student_id:

            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# --------------------------------
# 6. UPDATE STUDENT API
# --------------------------------

@app.put("/students/{student_id}")
def update_student(student_id: int, updated_data: dict):

    for student in students:

        if student["id"] == student_id:

            # Update student details
            updated_data["id"] = student_id

            student.update(updated_data)

            return {
                "message": "Student updated successfully",
                "student": student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# --------------------------------
# 7. DELETE STUDENT API
# --------------------------------

@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for student in students:

        if student["id"] == student_id:

            students.remove(student)

            return {
                "message": "Student deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# --------------------------------
# 8. SEARCH STUDENT API
# --------------------------------

@app.get("/search")
def search_student(name: str):

    result = []

    for student in students:

        if name.lower() in student["name"].lower():

            result.append(student)

    return {
        "search_result": result
    }'''

'''   2 nd version of main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.dependencies import get_db
from app.models.model import Student , User
from app.schemas.schema import StudentCreate, StudentUpdate, StudentResponse
from app.schemas.user_schema import UserCreate, UserResponse
from app.security.security import hash_password

import logging

from datetime import datetime, timedelta, timezone

from app.schemas.user_schema import (
    UserCreate,
    UserResponse,
    ForgotPasswordRequest,
    ResetPasswordRequest
)

from app.security.security import (
    hash_password,
    generate_reset_token,
    hash_reset_token,
    send_password_reset_email
)

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models.model import User
from app.schemas.user_schema import UserLogin
from app.security.security import verify_password, create_access_token

logger = logging.getLogger(__name__)

app = FastAPI(title="Student Management System")


# CREATE STUDENT
@app.post("/students/", response_model=StudentResponse, status_code=201)
def create_student(student_data: StudentCreate, db: Session = Depends(get_db)):

    new_student = Student(
        name=student_data.name,
        email=student_data.email,
        department=student_data.department,
        age=student_data.age
    )

    db.add(new_student)

    try:
        db.commit()
        db.refresh(new_student)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    return new_student


# GET ALL STUDENTS
@app.get("/students/", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):

    students = db.query(Student).all()

    return students


# GET STUDENT BY ID
@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):

    student = db.query(Student).filter(Student.id == student_id).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# UPDATE STUDENT
@app.put("/students/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student_data: StudentUpdate,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(Student.id == student_id).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    student.name = student_data.name
    student.email = student_data.email
    student.department = student_data.department
    student.age = student_data.age

    try:
        db.commit()
        db.refresh(student)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email already belongs to another student"
        )

    return student


# DELETE STUDENT
@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):

    student = db.query(Student).filter(Student.id == student_id).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}


# USER REGISTRATION
@app.post(
    "/auth/register",
    response_model=UserResponse,
    status_code=201
)
def register_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    hashed_password = hash_password(user_data.password)

    new_user = User(
        name=user_data.name,
        email=user_data.email,
        hashed_password=hashed_password
    )

    db.add(new_user)

    try:
        db.commit()
        db.refresh(new_user)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    return new_user

@app.post("/auth/forgot-password")
def forgot_password(
    request: ForgotPasswordRequest,
    db: Session = Depends(get_db)
):

    # Find user using email
    user = db.query(User).filter(
        User.email == request.email
    ).first()

    # Generic response prevents account enumeration
    if not user:
        return {
            "message": "If an account exists with this email, "
                       "password reset instructions will be sent."
        }

    # Generate secure token
    reset_token = generate_reset_token()

    # Store only token hash
    user.password_reset_token_hash = hash_reset_token(reset_token)

    # Set token expiry to 15 minutes
    user.password_reset_expires_at = (
        datetime.now(timezone.utc) + timedelta(minutes=15)
    )

    user.password_reset_used = False

    db.commit()

    # Send email
    try:
        send_password_reset_email(user.email, reset_token)

    except Exception:
        logger.exception("Failed to send password reset email")

        # Do not expose SMTP details or account existence
        return {
            "message": "If an account exists with this email, "
                       "password reset instructions will be sent."
        }

    return {
        "message": "If an account exists with this email, "
                   "password reset instructions will be sent."
    }

@app.post("/auth/reset-password")
def reset_password(
    request: ResetPasswordRequest,
    db: Session = Depends(get_db)
):

    # Hash the submitted token
    token_hash = hash_reset_token(request.token)

    # Find user using token hash
    user = db.query(User).filter(
        User.password_reset_token_hash == token_hash
    ).first()

    # Check token validity
    if not user:
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired reset token"
        )

    # Check whether token was already used
    if user.password_reset_used:
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired reset token"
        )

    # Check token expiry
    if (
        user.password_reset_expires_at is None
        or user.password_reset_expires_at <= datetime.now(timezone.utc)
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired reset token"
        )

    # Hash the new password
    user.hashed_password = hash_password(request.new_password)

    # Invalidate the reset token
    user.password_reset_used = True
    user.password_reset_token_hash = None
    user.password_reset_expires_at = None

    db.commit()

    return {
        "message": "Password reset successful"
    }

@app.post("/auth/login")
def login(
    user_data: UserLogin,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if not verify_password(
        user_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        data={"sub": str(user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

'''

from datetime import datetime, timedelta, timezone

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.dependencies import get_db
from app.models.model import User

from app.schemas.user_schema import (
    UserCreate,
    UserResponse,
    UserLogin,
    ForgotPasswordRequest,
    ResetPasswordRequest
)

from app.security.security import (
    hash_password,
    verify_password,
    create_access_token,
    generate_reset_token,
    hash_reset_token,
    send_password_reset_email
)

from app.routers.student import student_router


app = FastAPI(title="Student Management System")


# Include Student Router
app.include_router(student_router)


# -------------------------------
# USER REGISTRATION
# -------------------------------

@app.post(
    "/auth/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    hashed_password = hash_password(user.password)

    new_user = User(
        name=user.name,
        email=user.email,
        hashed_password=hashed_password,
        role="student"
    )

    db.add(new_user)

    try:
        db.commit()
        db.refresh(new_user)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    return new_user


# -------------------------------
# USER LOGIN
# -------------------------------

@app.post("/auth/login")
def login_user(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    db_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if db_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if not verify_password(
        user.password,
        db_user.hashed_password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        data={"sub": str(db_user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# -------------------------------
# FORGOT PASSWORD
# -------------------------------

@app.post("/auth/forgot-password")
def forgot_password(
    request: ForgotPasswordRequest,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == request.email
    ).first()

    # Generic response prevents account enumeration
    if user is None:
        return {
            "message": "If the account exists, a reset link has been sent."
        }

    reset_token = generate_reset_token()

    user.password_reset_token_hash = hash_reset_token(reset_token)

    user.password_reset_expires_at = (
        datetime.now(timezone.utc) + timedelta(minutes=15)
    )

    user.password_reset_used = False

    db.commit()

    send_password_reset_email(user.email, reset_token)

    return {
        "message": "If the account exists, a reset link has been sent."
    }


# -------------------------------
# RESET PASSWORD
# -------------------------------

@app.post("/auth/reset-password")
def reset_password(
    request: ResetPasswordRequest,
    db: Session = Depends(get_db)
):

    token_hash = hash_reset_token(request.token)

    user = db.query(User).filter(
        User.password_reset_token_hash == token_hash
    ).first()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid reset token"
        )

    if user.password_reset_used:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Reset token already used"
        )

    if user.password_reset_expires_at is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid reset token"
        )

    expiry = user.password_reset_expires_at

    # Handle a naive datetime if the database returns one
    if expiry.tzinfo is None:
        expiry = expiry.replace(tzinfo=timezone.utc)

    if expiry < datetime.now(timezone.utc):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Reset token expired"
        )

    user.hashed_password = hash_password(request.new_password)

    # Invalidate the token after successful use
    user.password_reset_used = True
    user.password_reset_token_hash = None
    user.password_reset_expires_at = None

    db.commit()

    return {
        "message": "Password reset successful"
    }
