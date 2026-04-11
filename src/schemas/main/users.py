from pydantic import BaseModel, ConfigDict, EmailStr,Field


class UserRequestADD(BaseModel):
    email: EmailStr = Field(...)
    password: str = Field(...)


class UserAdd(BaseModel):
    email: EmailStr = Field(...)
    hashed_password: str = Field(...)


class User(BaseModel):
    id: int
    email: EmailStr = Field(...)
    is_active: bool


class UserWithHashedPassword(User):
    hashed_password: str

    model_config = ConfigDict(from_attributes=True)