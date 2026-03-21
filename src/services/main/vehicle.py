from src.services.base import BaseService
from src.shemas.main.vehicle import VehicleAddRequest
from fastapi import Body

class VehicleService(BaseService):

    async def add_vehicle(self, data: VehicleAddRequest = Body()):
        res = await self.db.vehicle.add(data)
        await self.db.commit()
        return res


    async def get_vehicle(self, vehicle_id: int):
        res = await self.db.vehicle.get_one_or_none(id = vehicle_id)
        return res
