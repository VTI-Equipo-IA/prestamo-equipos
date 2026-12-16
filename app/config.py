from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_path: str = "prestamos.db"
    mail_api_url: str = "https://correo.example.com/api/send"
    mail_api_key: str = ""


settings = Settings()
