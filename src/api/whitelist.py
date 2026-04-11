from fastapi import APIRouter,Body
from src.schemas.main.whitelist import WhitelistAdd
from src.api.dependencies import MainDBDep
from src.services.main.whitelist import WhitelistService

router = APIRouter(prefix="/whitelist", tags=["Белый список"])

@router.get("/")
async def get_vehicles_in_whitelist(db: MainDBDep):
    whitelist = await WhitelistService(db).get_vehicles_in_whitelist()
    return {"status": "ok", "data": whitelist}

@router.get("/{id}")
async def check_vehicle_in_whitelist(id:int, db: MainDBDep):
    whitelist = await WhitelistService(db).check_vehicle_in_whitelist(id=id)

    if whitelist is None:
        result = "Данный автомобиль не находится в белом списке"
    else:
        result = "Данный автомобиль находится в белом списке"
    return {"status": result, "data": whitelist}

@router.delete("/{id}")
async def delete_vehicle_from_whitelist(id:int, db: MainDBDep):
    await WhitelistService(db).delete_vehicle_from_whitelist(id=id)
    return {"status": "ok"}

@router.post("/")
async def add_vehicle_to_whitelist(db: MainDBDep, data: WhitelistAdd = Body()):
    whitelist = await WhitelistService(db).add_vehicle_to_whitelist(data)
    return {"status": "ok", "data": whitelist}