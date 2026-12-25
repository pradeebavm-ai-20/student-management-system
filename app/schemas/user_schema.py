from pydantic import BaseModel, EmailStr, Field, ConfigDict


# User Registration Schema
class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128,description="Password must contain at least 8 characters"
    )
   
    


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

class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(
        min_length=8,
        max_length=128,
        description="New password must contain 8–128 characters"
    )    