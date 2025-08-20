"""
Core configuration module for the FastAPI application.

This module handles all configuration settings including:
- Security settings (JWT, passwords)
- Database configuration
- CORS settings
- Logging configuration
"""

import os
from typing import List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with environment variable support."""
    
    # Application metadata
    app_name: str = "NumbersMadeEasy API"
    app_version: str = "1.0.0"
    app_description: str = "A comprehensive API for NumbersMadeEasy application"
    
    # Security settings
    secret_key: str = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # CORS settings
    cors_origins: List[str] = ["*"]  # In production, specify your frontend domain
    cors_allow_credentials: bool = True
    cors_allow_methods: List[str] = ["*"]
    cors_allow_headers: List[str] = ["*"]
    
    # Database settings (for future use)
    database_url: str = "sqlite:///./test.db"
    
    # Logging settings
    log_level: str = "INFO"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Create global settings instance
settings = Settings()
