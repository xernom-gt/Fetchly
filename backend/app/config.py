import json
from typing import List, Union
from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Server configuration
    HOST: str = "127.0.0.1"
    PORT: int = 8000
    DEBUG: bool = True
    
    # Security
    CORS_ORIGINS: Union[List[str], str] = ["*"]
    
    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = 10
    ENFORCE_SECURITY_HEADERS: bool = True

    # Configure Pydantic to read from environment variables and optionally a .env file
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    @field_validator("CORS_ORIGINS", mode="before")
    @classmethod
    def assemble_cors_origins(cls, v: Union[str, List[str]]) -> List[str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, str) and v.startswith("["):
            try:
                return json.loads(v)
            except json.JSONDecodeError:
                return [i.strip() for i in v.replace("[", "").replace("]", "").split(",")]
        return v

# Global settings instance
settings = Settings()
