from src.models.main import VehiclesORM,DriversORM
from src.repositories.mappers.vehicles import VehiclesMapper
from src.repositories.base import BaseRepository
from sqlalchemy import select,func


class VehiclesRepository(BaseRepository):
    model = VehiclesORM
    mapper = VehiclesMapper


    async def get_filtered_by(
        self,
        driver_name: str,
        driver_last_name: str,
        driver_patronymic: str,
        plate_number: str,
        brand: str,
        model: str,
        color:str,
        limit: int,
        offset: int
    ):
        if driver_name or driver_last_name or driver_patronymic:
            query = select(self.model).join(DriversORM)
        else:
            query = select(self.model)

        if driver_name:
            query = query.filter(func.lower(DriversORM.first_name).contains(driver_name.strip().lower()))
        if driver_last_name:
            query = query.filter(func.lower(DriversORM.last_name).contains(driver_last_name.strip().lower()))
        if driver_patronymic:
            query = query.filter(func.lower(DriversORM.patronymic).contains(driver_patronymic.strip().lower()))

        if plate_number:
            query = query.filter(func.lower(self.model.plate_number).contains(plate_number.strip().lower()))
        if brand:
            query = query.filter(func.lower(self.model.brand).contains(brand.strip().lower()))
        if model:
            query = query.filter(func.lower(self.model.model).contains(model.strip().lower()))
        if color:
            query = query.filter(func.lower(self.model.color).contains(color.strip().lower()))

        query = query.limit(limit).offset(offset)
        res = (await self.session.execute(query)).scalars().all()
        return [self.mapper.map_to_domain_entity(entity) for entity in res]