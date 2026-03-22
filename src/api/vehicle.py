from src.shemas.main.vehicle import VehicleChangeRequest,VehicleAddRequest
from fastapi import APIRouter,Body
from src.api.dependencies import MainDBDep,PaginationDep
from src.services.main.vehicle import VehicleService

router = APIRouter(prefix="/api/vehicle", tags=["Транспортные средства"])

@router.get("")
async def get_vehicles(
    pagination: PaginationDep,
    db: MainDBDep,
    driver_name: str | None = None,
    driver_last_name: str | None = None,
    driver_patronymic: str | None = None,
    plate_number: str | None = None,
    brand: str | None = None,
    model: str | None = None,
    color: str | None = None
):
    res = await VehicleService(db).get_vehicles(
        pagination=pagination,
        driver_name = driver_name,
        driver_last_name = driver_last_name,
        driver_patronymic = driver_patronymic,
        plate_number=plate_number,
        brand=brand,
        model=model,
        color=color,
    )
    return {'status': 'OK', 'data': res}


@router.get("/{vehicle_id}")
async def get_vehicle(
    vehicle_id: int,
    db: MainDBDep
):
    res = await VehicleService(db).get_vehicle(vehicle_id = vehicle_id)
    return {'status': 'OK', 'data': res}

@router.post("")
async def add_vehicle(
    db: MainDBDep,
    data: VehicleAddRequest = Body()
):
    res = await VehicleService(db).add_vehicle(data)
    return {'status':'OK', 'data': res}

@router.patch("/{vehicle_id}")
async def change_vehicle(
    db: MainDBDep,
    vehicle_id: int,
    data: VehicleChangeRequest = Body(),
):
    res = await VehicleService(db).change_vehicle(vehicle_id = vehicle_id, data = data)
    return {'status': 'OK', 'data': res}




