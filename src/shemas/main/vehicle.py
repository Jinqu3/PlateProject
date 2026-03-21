from pydantic import BaseModel,ConfigDict,Field

class VehicleGetRequest(BaseModel):
    driver: int | None
    plate_number: str
    brand: str | None = Field(...,max_length=50)
    model: str | None = Field(...,max_length=50)
    color: str | None = Field(...,max_length=50)

class VehicleAddRequest(BaseModel):
    driver: int
    plate_number: str = Field(max_length=20)
    brand: str = Field(max_length=50)
    model: str = Field(max_length=50)
    color: str = Field(max_length=50)

class Vehicle(VehicleAddRequest):
    id: int

    model_config = ConfigDict(from_attributes=True)