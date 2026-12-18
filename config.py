from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    database_url: str
    greeting: str = "Добро пожаловать в гостевую книгу!"


settings = Settings()
