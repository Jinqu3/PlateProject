from pydantic import BaseModel,ConfigDict,Field


class VehicleAddRequest(BaseModel):
    driver_id: int
    plate_number: str = Field(...,max_length=20)
    brand: str = Field(...,max_length=50)
    model: str = Field(...,max_length=50)
    color: str = Field(...,max_length=50)

class VehicleChangeRequest(BaseModel):
    driver_id: int | None
    plate_number: str | None = Field(None,max_length=20)
    brand: str | None= Field(None,max_length=50)
    model: str | None= Field(None,max_length=50)
    color: str | None= Field(None,max_length=50)

class Vehicle(VehicleAddRequest):
    id: int

    model_config = ConfigDict(from_attributes=True)