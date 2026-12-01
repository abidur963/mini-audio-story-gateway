
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    external_api_base_url: str = "https://jsonplaceholder.typicode.com"
    external_api_timeout: float = 15.0

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
