from pydantic import BaseModel, ConfigDict, Field


# Schema for creating a student
class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str
    department: str
    age: int = Field(ge=1, le=120)


# Schema for updating a student
class StudentUpdate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str
    department: str
    age: int = Field(ge=1, le=120)


# Schema for returning student details
class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    department: str
    age: int

    model_config = ConfigDict(from_attributes=True)