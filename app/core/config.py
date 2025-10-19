from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Spy Cat Agency API"
    DATABASE_URL: str = "sqlite:///sca.db"
    THECATAPI_URL: str = "https://api.thecatapi.com/v1/breeds"
    THECATAPI_KEY: str | None = None
    DEBUG: bool = False

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
