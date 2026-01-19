from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(
        min_length=4,
        max_length=16,
        description="Password must be between 4 and 16 characters"
    )

class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(
        min_length=4,
        max_length=16,
        description="Password must be between 4 and 16 characters"
    )
