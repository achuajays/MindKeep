from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    GROQ_API_KEY: str = ""
    DATABASE_URL: str
    SECRET_KEY: str = "secret"

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
