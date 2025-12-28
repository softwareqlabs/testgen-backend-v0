from pydantic_settings import BaseSettings
from typing import List, Optional

class Settings(BaseSettings):
    OPENAI_API_KEY: str
    OPENAI_MODEL: str
    DATABASE_URL: str
    FILE_STORAGE_PATH: str
    API_KEYS: Optional[str] = None  # Comma-separated API keys
    RATE_LIMIT_REQUESTS: int = 4  # Requests per minute
    RATE_LIMIT_PERIOD: int = 60  # Seconds

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False

    def get_api_keys(self) -> list:
        """Parse comma-separated API keys from env string."""
        if not self.API_KEYS:
            return []
        return [key.strip() for key in self.API_KEYS.split(",")]

settings = Settings()