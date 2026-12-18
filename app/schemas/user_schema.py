from pydantic import BaseModel, EmailStr, Field, ConfigDict


# User Registration Schema
class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


# User Response Schema
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str

    model_config = ConfigDict(from_attributes=True)

# User Login Schema
class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)    