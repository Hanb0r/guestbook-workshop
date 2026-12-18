from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    database_url: str
    version: str = "dev"
    greeting: str = "Добро пожаловать в гостевую книгу v1.1!"


settings = Settings()
