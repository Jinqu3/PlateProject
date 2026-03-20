from typing import Optional,Dict,Type
from sqlalchemy.ext.asyncio import async_sessionmaker

class DBManager:

    def __init__(
        self,
        session_factory: async_sessionmaker,
        repositories: Optional[Dict[str,Type], None] = None,
    ):
        self.session_factory = session_factory
        self.repositories = repositories

    async def __aenter__(self):
        self.session = self.session_factory()

        for name, repository in self.repositories.items():
            setattr(self, name, repository(self.session))

        return self

    async def __aexit__(self,*args):
        await self.session.rollback()
        await self.session.close()

    async def commit(self):
        await self.session.commit()

    async def rollback(self):
        await self.session.rollback()