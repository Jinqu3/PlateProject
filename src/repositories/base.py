from src.repositories.mappers.base import DataMapper
from sqlalchemy import select,insert,update,delete
from pydantic import BaseModel

class BaseRepository:
    model = None
    mapper: DataMapper = None

    def __init__(self, session):
        self.session = session

    async def get_filtered(self,*filter,**filter_by):
        get_stmt = select(self.model).filter(*filter).filter_by(**filter_by)
        result = (await self.session.execute(get_stmt)).scalars().all()
        return [self.mapper.map_to_domain_entity(entity) for entity in result ]

    async def get_all(self):
        return await self.get_filtered()

    async def get_one_or_none(self,*filter,**filter_by):
        get_stmt = select(self.model).filter(*filter).filter_by(**filter_by)
        result = (await self.session.execute(get_stmt)).scalars().one_or_none()
        if result is None:
            return None
        return self.mapper.map_to_domain_entity(result)


    async def add(self, data: BaseModel):
        add_stmt = insert(self.model).values(**data.model_dump()).returning(self.model)
        result = (await self.session.execute(add_stmt)).scalars().one()
        return self.mapper.map_to_domain_entity(result)


    async def update(self, data: BaseModel, exclude_unset: bool = True, **filter_by):
        if not await self.get_one_or_none(**filter_by):
            return Exception

        update_stmt = update(self.model).filter_by(**filter_by).values(**data.model_dump(exclude_unset=exclude_unset)).returning(self.model)
        result = (await self.session.execute(update_stmt)).scalars().one()
        return self.mapper.map_to_domain_entity(result)

    async def delete(self, **filter_by):
        delete_stmt = delete(self.model).filter_by(**filter_by)
        await self.session.execute(delete_stmt)
