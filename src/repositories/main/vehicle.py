from src.models.main import VehiclesORM
from src.repositories.mappers.vehicle import VehicleMapper
from src.repositories.base import BaseRepository


class VehicleRepository(BaseRepository):
    model = VehiclesORM
    mapper = VehicleMapper
