from fastapi import APIRouter,Body
from datetime import datetime, timezone

from src.api.dependencies import MainDBDep, PaginationDep
from src.services.main.drivers import DriversService
from src.shemas.main.drivers import DriverAddRequest,DriverChangeRequest

router = APIRouter(prefix="/api/drivers", tags=["Водители"])

@router.get("")
async def get_drivers(
    pagination: PaginationDep,
    db: MainDBDep,
    first_name: str | None = None,
    last_name: str | None = None,
    patronymic: str | None = None,
    first_phone_number: str | None = None,
    second_phone_number: str | None = None,
    email: str | None = None,
):
    res = await DriversService(db).get_drivers(
        pagination=pagination,
        first_name = first_name,
        last_name = last_name,
        patronymic = patronymic,
        first_phone_number = first_phone_number,
        second_phone_number = second_phone_number,
        email = email
    )
    return {'status': 'OK', 'data': res}


@router.get("/{driver_id}")
async def get_driver(
    driver_id: int,
    db: MainDBDep
):
    res = await DriversService(db).get_driver(driver_id = driver_id)
    return {'status': 'OK', 'data': res}

@router.post("")
async def add_driver(
    db: MainDBDep,
    data: DriverAddRequest = Body()
):
    res = await DriversService(db).add_driver(data)
    return {'status':'OK', 'data': res}

@router.patch("/{driver_id}")
async def change_driver(
    db: MainDBDep,
    driver_id: int,
    data: DriverChangeRequest = Body(),
):
    res = await DriversService(db).change_driver(driver_id = driver_id, data = data)
    return {'status': 'OK', 'data': res}

@router.delete("/{driver_id}")
async def delete_driver(
    db: MainDBDep,
    driver_id: int,
):
    await DriversService(db).delete_driver(driver_id = driver_id)
    return {'status': 'OK'}





