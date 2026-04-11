from src.models.main import WhitelistORM
from src.repositories.base import BaseRepository
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from src.repositories.mappers.whitelist import WhitelistMapper
from src.schemas.main.whitelist import WhitelistGet


class WhitelistRepository(BaseRepository):
    model = WhitelistORM
    mapper = WhitelistMapper

    async def get_filtered(self, *filter, **filter_by):
        get_stmt = select(self.model).options(joinedload(self.model.vehicle)).filter(*filter).filter_by(**filter_by)
        result = (await self.session.execute(get_stmt)).scalars().all()
        return [WhitelistGet.model_validate(entity) for entity in result]


    async def get_one_or_none(self, *filter, **filter_by):
        get_stmt = select(self.model).options(joinedload(self.model.vehicle)).filter(*filter).filter_by(**filter_by)
        result = (await self.session.execute(get_stmt)).scalars().one_or_none()
        if result is None:
            return None
        return WhitelistGet.model_validate(result)
