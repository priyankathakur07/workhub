from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "WorkHub API"
    app_version: str = "1.0.0"
    debug: bool = False
    database_url: str

    model_config = SettingsConfigDict(
        env_file=".env"
    )


settings = Settings() #instance of our Settings class and loads the configuration values.