from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    DATABASE_URL: str = False
    DEBUG: bool = False
    ORS_API_KEY: str = None

    model_config = SettingsConfigDict(env_file=".env")



settings = Settings()