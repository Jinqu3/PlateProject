from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import text
from src.config import settings
import asyncio

main_engine = create_async_engine(settings.MAIN_DB_URL, echo=True)
main_async_session = async_sessionmaker(main_engine, expire_on_commit=False)

analytics_engine = create_async_engine(settings.ANALYTICS_DB_URL, echo=True)
analytics_async_session = async_sessionmaker(analytics_engine, expire_on_commit=False)

class Main_Base(DeclarativeBase):
    pass

class Analytics_Base(DeclarativeBase):
    pass
