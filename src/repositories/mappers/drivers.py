from src.repositories.mappers.base import DataMapper
from src.models.main.drivers import DriversORM
from src.schemas.main.drivers import Driver


class DriversMapper(DataMapper):
    db_model = DriversORM
    schema = Driver

