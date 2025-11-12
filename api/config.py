"""
Production configuration management
"""
import os
from pathlib import Path
from typing import Optional

class ProductionConfig:
    """Production-ready configuration"""
    
    # API Settings
    API_TITLE: str = os.getenv("API_TITLE", "Smart MES PDM API")
    API_VERSION: str = os.getenv("API_VERSION", "0.1.0")
    API_DESCRIPTION: str = os.getenv(
        "API_DESCRIPTION",
        "Production-ready Predictive Maintenance API for Automotive Industry"
    )
    
    # Server Settings
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    RELOAD: bool = os.getenv("RELOAD", "false").lower() == "true"
    
    # Model Settings
    MODEL_DIR: Path = Path(os.getenv("MODEL_DIR", "./models/latest"))
    MODEL_TIMEOUT: int = int(os.getenv("MODEL_TIMEOUT", "30"))
    
    # Data Settings
    MAX_PREDICTIONS_PER_REQUEST: int = int(os.getenv("MAX_PREDICTIONS_PER_REQUEST", "1000"))
    HISTORY_LIMIT: int = int(os.getenv("HISTORY_LIMIT", "10000"))
    
    # Security Settings
    CORS_ORIGINS: list = os.getenv("CORS_ORIGINS", "*").split(",")
    RATE_LIMIT_ENABLED: bool = os.getenv("RATE_LIMIT_ENABLED", "false").lower() == "true"
    RATE_LIMIT_PER_MINUTE: int = int(os.getenv("RATE_LIMIT_PER_MINUTE", "100"))
    
    # Logging Settings
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = os.getenv("LOG_FILE", "api.log")
    
    # Monitoring
    ENABLE_METRICS: bool = os.getenv("ENABLE_METRICS", "true").lower() == "true"
    METRICS_ENDPOINT: str = os.getenv("METRICS_ENDPOINT", "/advanced/performance")
    
    @classmethod
    def validate(cls):
        """Validate configuration"""
        if not cls.MODEL_DIR.exists():
            raise ValueError(f"Model directory not found: {cls.MODEL_DIR}")
        return True

