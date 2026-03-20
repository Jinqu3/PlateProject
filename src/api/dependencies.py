from fastapi import Depends

from src.database import async_session
from src.utils.db_manager import DBManager
from typing import Annotated

async def get_main_db():
    async with DBManager(
        session_factory=async_session,
        repositories={}
    ) as db:
        yield db

async def get_analytics_db():
    async with DBManager(
        session_factory=async_session,
        repositories={}
    ) as db:
        yield db

MainDBDep = Annotated[DBManager,Depends(get_main_db)]
AnalyticsDBDep = Annotated[DBManager,Depends(get_analytics_db)]
