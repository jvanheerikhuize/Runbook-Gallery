"""
Application Configuration
"""

import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""
    
    # Server
    SERVER_HOST: str = "0.0.0.0"
    SERVER_PORT: int = 8080
    DEBUG: bool = False
    
    # Database
    DATABASE_URL: str = "postgresql://runbook_user:password@localhost:5432/runbook_gallery"
    
    # Authentication
    AUTH_ISSUER: str = "https://auth.example.com"
    AUTH_TOKEN_EXPIRY: int = 3600
    
    # CORS
    CORS_ORIGINS: list = ["*"]
    
    # Logging
    LOG_LEVEL: str = "info"
    LOG_FORMAT: str = "json"
    
    # Execution
    EXECUTION_TIMEOUT: int = 300
    MAX_RETRIES: int = 3
    
    # Audit
    AUDIT_ENABLED: bool = True
    AUDIT_RETENTION_DAYS: int = 365
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
