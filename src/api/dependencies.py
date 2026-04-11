from fastapi import Depends, HTTPException,Request,Query
from typing import Annotated
from pydantic import BaseModel

from src.repositories.main.vehicles import VehiclesRepository
from src.repositories.main.drivers import DriversRepository
from src.repositories.main.users import UsersRepository
from src.repositories.main.whitelist import WhitelistRepository
from src.services.main.users import UsersService
from src.database import main_async_session,analytics_async_session
from src.utils.db_manager import DBManager


class PaginationParams(BaseModel):
    page: Annotated[int | None, Query(default=1, ge=1, title="Page")]
    per_page: Annotated[int | None, Query(default=10, ge=1, le=30, title="PerPage")]

PaginationDep = Annotated[PaginationParams, Depends()]

def get_token(request: Request) -> str:
    access_token = request.cookies.get("access_token", None)
    if not access_token:
        raise HTTPException(status_code=401, detail="Token not found")
    return access_token


def get_current_user_id(access_token: str = Depends(get_token)) -> int:
    data = UsersService().decode_token(access_token)
    return data["user_id"]


async def get_main_db():
    async with DBManager(
        session_factory=main_async_session,
        repositories={
            'vehicle': VehiclesRepository,
            'driver': DriversRepository,
            'users': UsersRepository,
            'whitelist': WhitelistRepository,
        },
    ) as db:
        yield db

async def get_analytics_db():
    async with DBManager(
        session_factory=analytics_async_session,
        repositories={}
    ) as db:
        yield db

MainDBDep = Annotated[DBManager,Depends(get_main_db)]
AnalyticsDBDep = Annotated[DBManager,Depends(get_analytics_db)]
UserDep = Annotated[int, Depends(get_current_user_id)]
