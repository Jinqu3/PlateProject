from src.models.main import WhitelistORM
from src.repositories.base import BaseRepository
from src.repositories.mappers.whitelist import WhitelistMapper


class WhitelistRepository(BaseRepository):
    model = WhitelistORM
    mapper = WhitelistMapper