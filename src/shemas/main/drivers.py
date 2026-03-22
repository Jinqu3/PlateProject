from pydantic import BaseModel,ConfigDict,Field
from datetime import datetime

class DriverAddRequest(BaseModel):
    first_name: str = Field(...,max_length=100)
    last_name: str = Field(...,max_length=100)
    patronymic: str = Field(...,max_length=100)
    first_phone_number: str = Field(...,max_length=12)
    second_phone_number: str | None= Field(None,max_length=12)
    email: str | None = Field(max_length=50)

class DriverAdd(BaseModel):
    first_name: str = Field(...,max_length=100)
    last_name: str = Field(...,max_length=100)
    patronymic: str = Field(...,max_length=100)
    first_phone_number: str = Field(...,max_length=12)
    second_phone_number: str | None= Field(None,max_length=12)
    email: str | None = Field(max_length=50)
    created_at: datetime = Field(...)

class DriverChangeRequest(BaseModel):
    first_name: str | None = Field(None,max_length=100)
    last_name: str | None= Field(None,max_length=100)
    patronymic: str | None= Field(None,max_length=100)
    first_phone_number: str | None= Field(None,max_length=12)
    second_phone_number: str | None= Field(None,max_length=12)
    email: str | None= Field(None,max_length=50)


class Driver(DriverAddRequest):
    id: int

    model_config = ConfigDict(from_attributes=True)


