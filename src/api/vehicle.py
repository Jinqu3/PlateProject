from src.shemas.main.vehicle import VehicleGetRequest,VehicleAddRequest
from fastapi import APIRouter,Body
from src.api.dependencies import MainDBDep
from src.services.main.vehicle import VehicleService

router = APIRouter(prefix="/api/vehicle", tags=["Транспортные средства"])

@router.get("")
async def get_vehicles(
    db: MainDBDep
):
    pass


@router.get("/{vehicle_id}")
async def get_vehicle(
    vehicle_id: int,
    db: MainDBDep
):
    res = await VehicleService(db).get_vehicle(vehicle_id = vehicle_id)
    return {'status': 'OK', 'result': res}

@router.post("")
async def add_vehicle(
    db: MainDBDep,
    data: VehicleAddRequest = Body()
):
    res = await VehicleService(db).add_vehicle(data)
    return {'status':'OK', 'result': res}

@router.patch("/{vehicle_id}")
async def change_vehicle(
    vehicle_id: int,
    db: MainDBDep
):
    pass




