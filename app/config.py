from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql://zero_due:zero_due@localhost:5432/zero_due"
    app_name: str = "zero-due-api"
    debug: bool = False

    model_config = {"env_file": ".env"}


settings = Settings()
