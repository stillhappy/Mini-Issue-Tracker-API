from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql+asyncpg://tracker:tracker_secret@localhost:5432/issue_tracker"

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = Settings()