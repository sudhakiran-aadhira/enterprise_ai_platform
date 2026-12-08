

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "Enterprise AI Platform"
    DEBUG: bool = True
    ENVIRONMENT: str = "development"

    DATABASE_URL: str = "sqlite:///./enterprise.db"

    MONGODB_URL: str = "mongodb://localhost:27017"
    MONGODB_DATABASE: str = "enterprise_ai"

    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_COLLECTION: str = "enterprise_documents"

    REDIS_URL: str = "redis://localhost:6379/0"

    SECRET_KEY: str = "change-this-secret-key"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()