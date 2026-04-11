from src.models.main.users import UsersORM
from src.schemas.main.users import User
from src.repositories.mappers.base import DataMapper

class UserDataMapper(DataMapper):
    db_model = UsersORM
    schema = User