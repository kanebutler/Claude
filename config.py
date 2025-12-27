"""Configuration management for Google Maps Scraper."""

from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings with environment variable support."""

    # Scraping Settings
    DEFAULT_DELAY: float = 3.0  # Delay between requests in seconds
    MAX_RETRIES: int = 3  # Maximum retry attempts for failed requests
    TIMEOUT: int = 30  # Request timeout in seconds
    MAX_RESULTS_PER_QUERY: int = 500  # Maximum results to fetch per search query

    # User Agent
    USER_AGENT: str = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )

    # Proxy Settings
    USE_PROXY: bool = False
    PROXY_URL: Optional[str] = None
    PROXY_LIST_FILE: Optional[str] = None

    # Rate Limiting
    REQUESTS_PER_MINUTE: int = 20
    CONCURRENT_REQUESTS: int = 5

    # Output Settings
    DEFAULT_OUTPUT_FORMAT: str = "csv"
    OUTPUT_DIRECTORY: str = "./output"

    # API Settings
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_WORKERS: int = 4

    # Web UI Settings
    WEB_UI_PORT: int = 8501
    WEB_UI_HOST: str = "0.0.0.0"

    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: Optional[str] = None

    # Database (for job tracking)
    DATABASE_URL: str = "sqlite:///./scraper.db"

    # Search Settings
    DEFAULT_LANGUAGE: str = "en"
    DEFAULT_REGION: str = "us"

    # Cache Settings
    ENABLE_CACHE: bool = True
    CACHE_TTL: int = 3600  # Cache TTL in seconds (1 hour)
    CACHE_DIR: str = "./.cache"

    class Config:
        """Pydantic configuration."""
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# Create global settings instance
settings = Settings()


def get_settings() -> Settings:
    """Get application settings."""
    return settings


def create_output_dir():
    """Create output directory if it doesn't exist."""
    try:
        os.makedirs(settings.OUTPUT_DIRECTORY, exist_ok=True)
    except (PermissionError, OSError) as e:
        # If we can't create the directory (e.g., read-only filesystem),
        # just log a warning and continue
        import logging
        logging.warning(f"Could not create output directory: {e}")


def create_cache_dir():
    """Create cache directory if it doesn't exist."""
    if settings.ENABLE_CACHE:
        try:
            os.makedirs(settings.CACHE_DIR, exist_ok=True)
        except (PermissionError, OSError) as e:
            # If we can't create the directory, disable caching
            import logging
            logging.warning(f"Could not create cache directory: {e}. Caching disabled.")
            settings.ENABLE_CACHE = False
