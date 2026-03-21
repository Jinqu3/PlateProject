from src.repositories.mappers.base import DataMapper
from src.models.main.vehicle import VehiclesORM
from src.shemas.main.vehicle import Vehicle


class VehicleMapper(DataMapper):
    db_model = VehiclesORM
    schema = Vehicle
