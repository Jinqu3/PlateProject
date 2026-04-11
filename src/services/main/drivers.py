from src.services.base import BaseService
from src.schemas.main.drivers import DriverAddRequest,DriverChangeRequest,DriverAdd
from fastapi import Body
from src.api.dependencies import PaginationDep
from datetime import datetime


class DriversService(BaseService):

    async def add_driver(self, data: DriverAddRequest = Body()):
        res = await self.db.driver.add(data)
        await self.db.commit()
        return res

    async def get_drivers(self,
        pagination: PaginationDep,
        first_name: str,
        last_name: str,
        patronymic: str,
        first_phone_number: str,
        second_phone_number: str,
        email: str
    ):
        per_page = pagination.per_page or 10
        return await self.db.driver.get_filtered_by(
            first_name=first_name,
            last_name=last_name,
            patronymic=patronymic,
            first_phone_number=first_phone_number,
            second_phone_number=second_phone_number,
            email=email,
            limit=per_page,
            offset=per_page * (pagination.page - 1)
        )

    async def get_driver(self, driver_id: int):
        res = await self.db.driver.get_one_or_none(id = driver_id)
        return res

    async def change_driver(self, driver_id: int, data: DriverChangeRequest = Body()):
        res = await self.db.driver.update(id = driver_id, data = data)
        await self.db.commit()
        return res

    async def delete_driver(self, driver_id: int):
        await self.db.driver.delete(id = driver_id)
        await self.db.commit()

