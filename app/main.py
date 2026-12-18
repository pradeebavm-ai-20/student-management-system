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


from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.dependencies import get_db
from app.models.model import Student , User
from app.schemas.schema import StudentCreate, StudentUpdate, StudentResponse
from app.schemas.user_schema import UserCreate, UserResponse
from app.security.security import hash_password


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