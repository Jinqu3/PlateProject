from src.services.base import BaseService
from src.schemas.main.vehicles import VehicleAddRequest, VehicleChangeRequest
from fastapi import Body
from src.api.dependencies import PaginationDep

class VehiclesService(BaseService):

    async def add_vehicle(self, data: VehicleAddRequest = Body()):
        res = await self.db.vehicle.add(data)
        await self.db.commit()
        return res

    async def get_vehicles(self,
        pagination: PaginationDep,
        driver_name: str,
        driver_last_name:str,
        driver_patronymic: str,
        plate_number: str,
        brand: str,
        model: str,
        color: str,
    ):
        per_page = pagination.per_page or 10
        return await self.db.vehicle.get_filtered_by(
            driver_name=driver_name,
            driver_last_name=driver_last_name,
            driver_patronymic=driver_patronymic,
            plate_number=plate_number,
            brand=brand,
            model=model,
            color=color,
            limit=per_page,
            offset=per_page * (pagination.page - 1)
        )

    async def get_vehicle(self, vehicle_id: int):
        res = await self.db.vehicle.get_one_or_none(id = vehicle_id)
        return res

    async def change_vehicle(self, vehicle_id: int, data: VehicleChangeRequest = Body()):
        res = await self.db.vehicle.update(id = vehicle_id, data = data)
        await self.db.commit()
        return res

    async def delete_vehicle(self, vehicle_id: int):
        await self.db.vehicle.delete(id = vehicle_id)
        await self.db.commit()

