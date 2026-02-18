"""Application configuration."""
import os


DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://app_user:changeme@localhost:5432/myapp"
)

REDIS_URL = os.environ.get("REDIS_URL", "redis://localhost:6379/0")

SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-in-production")

ALLOWED_ORIGINS = [
    "https://app.example.com",
    "https://staging.example.com",
]

LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO")
