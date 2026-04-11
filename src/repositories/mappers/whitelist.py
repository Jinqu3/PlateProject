from src.repositories.mappers.base import DataMapper
from src.models.main.whitelist import WhitelistORM
from src.schemas.main.whitelist import Whitelist


class WhitelistMapper(DataMapper):
    db_model = WhitelistORM
    schema = Whitelist

