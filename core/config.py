import os
from dotenv import load_dotenv

# load env variables from .env
load_dotenv()

class Settings:
    # URLs allowed for CORS - now from single URLS variable
    URLS = os.getenv("URLS", "")
    
    # Parse URLS string into list (split by comma, strip whitespace, filter empty)
    CORS_ORIGINS = [
        url.strip() 
        for url in URLS.split(",") 
        if url.strip()
    ] if URLS else []

    # API Keys
    API_KEY_NAME = os.getenv("API_KEY_NAME", "X-API-Key")
    API_KEY_VALUE = os.getenv("API_SECRET_KEY")

    # Debug mode — enables verbose response logging
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"

    # constant for allowed mime types
    ALLOWED_MIME_TYPES = ["application/pdf", "image/jpeg", "image/png", "image/jpg"]

    @staticmethod
    def validate_env():
        if not Settings.API_KEY_VALUE:
            raise RuntimeError("Environment variable API_SECRET_KEY is not set.")

# validate on import
Settings.validate_env()
settings = Settings()