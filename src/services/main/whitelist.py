from src.services.base import BaseService
from src.schemas.main.whitelist import WhitelistAdd

class WhitelistService(BaseService):

    async def get_vehicles_in_whitelist(self):
        result = await self.db.whitelist.get_filtered()
        return result

    async def check_vehicle_in_whitelist(self,id:int):
        result = await self.db.whitelist.get_one_or_none(vehicle_id=id)
        return result

    async def delete_vehicle_from_whitelist(self,id:int):
        await self.db.whitelist.delete(vehicle_id=id)
        await self.db.commit()

    async def add_vehicle_to_whitelist(self, data: WhitelistAdd):
        result = await self.db.whitelist.add(data)
        await self.db.commit()
        return result