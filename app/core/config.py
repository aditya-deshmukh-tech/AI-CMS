from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    llm_auth_key: str
    llm_model: str
    llm_url: str

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()