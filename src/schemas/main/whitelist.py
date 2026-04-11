from pydantic import BaseModel,ConfigDict,Field
from src.schemas.main.vehicles import Vehicle

class WhitelistAdd(BaseModel):
    vehicle_id: int = Field(...)

class WhitelistGet(BaseModel):
    vehicle: Vehicle

    model_config = ConfigDict(from_attributes=True)

class Whitelist(WhitelistAdd):
    id: int
    is_active: bool

    model_config = ConfigDict(from_attributes=True)