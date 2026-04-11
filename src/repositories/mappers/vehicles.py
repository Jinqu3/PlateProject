from src.repositories.mappers.base import DataMapper
from src.models.main.vehicles import VehiclesORM
from src.schemas.main.vehicles import Vehicle


class VehiclesMapper(DataMapper):
    db_model = VehiclesORM
    schema = Vehicle
