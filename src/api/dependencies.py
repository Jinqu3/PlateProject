from fastapi import Depends, HTTPException,Request
from typing import Annotated
import jwt

from src.repositories.main.vehicle import VehicleRepository
from src.database import main_async_session,analytics_async_session
from src.utils.db_manager import DBManager
from src.config import settings

def get_token(request: Request) -> str:
    access_token = request.cookies.get("access_token", None)
    if not access_token:
        raise HTTPException(status_code=401, detail="Token not found")
    return access_token

def get_current_user_id(access_token: str = Depends(get_token)) -> int:
    try:
        data = jwt.decode(access_token, settings.JWT_SECRET_KEY, algorithms=settings.JWT_ALGORITHM)
    except jwt.exceptions.DecodeError:
        raise HTTPException(status_code=401, detail="Invalid token")
    return data

async def get_main_db():
    async with DBManager(
        session_factory=main_async_session,
        repositories={'vehicle': VehicleRepository},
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
UserDep = Depends(get_current_user_id)
