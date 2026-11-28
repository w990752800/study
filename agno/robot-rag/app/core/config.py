from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "Robot RAG Document Service"

    DATABASE_URL: str

    UPLOAD_DIR: str = "storage/uploads"

    EMBEDDING_MODEL: str = "BAAI/bge-m3"

    EMBEDDING_DIMENSION: int = 1024

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()