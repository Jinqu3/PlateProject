from pydantic_settings import BaseSettings
from pathlib import Path

class Settings(BaseSettings):
    MAIN_DB_NAME: str
    MAIN_DB_HOST: str
    MAIN_DB_PORT: int
    MAIN_DB_PASS: str
    MAIN_DB_USER: str

    ANALYTICS_DB_NAME: str
    ANALYTICS_DB_HOST: str
    ANALYTICS_DB_PORT: int
    ANALYTICS_DB_PASS: str
    ANALYTICS_DB_USER: str

    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int


    @property
    def MAIN_DB_URL(self):
        return f"postgresql+asyncpg://{self.MAIN_DB_USER}:{self.MAIN_DB_PASS}@{self.MAIN_DB_HOST}:{self.MAIN_DB_PORT}/{self.MAIN_DB_NAME}"

    @property
    def ANALYTICS_DB_URL(self):
        return f"postgresql+asyncpg://{self.ANALYTICS_DB_USER}:{self.ANALYTICS_DB_PASS}@{self.ANALYTICS_DB_HOST}:{self.ANALYTICS_DB_PORT}/{self.ANALYTICS_DB_NAME}"

    class Config:
        env_file = Path(__file__).parent.parent / ".env"

settings = Settings()
