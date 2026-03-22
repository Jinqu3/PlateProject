from src.repositories.base import BaseRepository
from src.models.main.drivers import DriversORM
from src.repositories.mappers.drivers import DriversMapper
from sqlalchemy import select

class DriversRepository(BaseRepository):
    model = DriversORM
    mapper = DriversMapper

    async def get_filtered_by(
        self,
        first_name: str,
        last_name: str,
        patronymic: str,
        first_phone_number: str,
        second_phone_number: str,
        email: str,
        limit: int,
        offset: int
    ):
        query = select(self.model)

        if first_name:
            query = query.filter(func.lower(self.model.first_name).contains(first_name.strip().lower()))
        if last_name:
            query = query.filter(func.lower(self.model.last_name).contains(last_name.strip().lower()))
        if patronymic:
            query = query.filter(func.lower(self.model.patronymic).contains(patronymic.strip().lower()))
        if first_phone_number:
            query = query.filter(func.lower(self.model.first_phone_number).contains(first_phone_number.strip().lower()))
        if second_phone_number:
            query = query.filter(func.lower(self.model.second_phone_number).contains(second_phone_number.strip().lower()))
        if email:
            query = query.filter(func.lower(self.model.email).contains(email.strip().lower()))


        query = query.limit(limit).offset(offset)
        res = (await self.session.execute(query)).scalars().all()
        return [self.mapper.map_to_domain_entity(entity) for entity in res]