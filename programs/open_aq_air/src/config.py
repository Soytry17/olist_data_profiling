from dataclasses import dataclass
import os
from dotenv import load_dotenv
load_dotenv()
@dataclass(frozen=True)
class Config:
    API_URL: str = os.getenv("API_URL", "")
    API_COUNTRY: str = os.getenv("API_COUNTRY", "")
    API_LIMIT: int = int(os.getenv("API_LIMIT", "10"))
    API_MAX_RETRIES: int = int(os.getenv("API_MAX_RETRIES", "3"))
    API_TIMEOUT: int = int(os.getenv("API_TIMEOUT", "10"))
    OUTPUT_PATH: str = os.getenv("OUTPUT_PATH", "./data/cleaned/")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = os.getenv("LOG_FILE", "logs/pipeline.log")
    LOG_DIR: str = os.getenv("LOG_DIR", "logs")
    API_KEY: str = os.getenv("API_KEY", "")
    MAX_PAGES: int = int(os.getenv("MAX_PAGES", "10"))

config = Config()