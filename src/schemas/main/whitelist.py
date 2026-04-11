from pydantic import BaseModel,ConfigDict,Field

class WhitelistAdd(BaseModel):
    vehicle_id: int = Field(...)

class Whitelist(WhitelistAdd):
    id: int
    is_active: bool

    model_config = ConfigDict(from_attributes=True)