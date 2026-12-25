from pathlib import Path
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    PROJECT_NAME: str = "Virtual Vogue Try-On Module"
    
    # Active connector: "pollinations" | "gemini" | "appnation" | "mock"
    CONNECTOR_TYPE: str = "gemini"

    # Pollinations Gen API
    POLLINATIONS_API_KEY: str = ""
    POLLINATIONS_MODEL: str = "google/gemini-2.5-flash-image"  # e.g. "flux", "black-forest-labs/flux.1-schnell"

    # Google Gemini & Other AI Keys
    GEMINI_API_KEY: str = ""
    GEMINI_IMAGE_MODEL: str = "gemini-3.1-flash-image"
    APPNATION_API_KEY: str = ""
    MODEL_TRYON_URL: str = ""

    # Storage & Upload limits
    UPLOAD_DIR: Path = Path("uploads/results")
    MAX_UPLOAD_SIZE_MB: int = 10

    # CORS
    ALLOWED_ORIGINS: List[str] = ["*"]


settings = Settings()