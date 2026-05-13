from functools import lru_cache
from pydantic import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    REDIS_URL: str
    SECRET_KEY: str = "replace-me"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    ANCHOR_DATE: str = "2026-01-12"
    LOCAL_MODE: bool = True
    EXPORT_PATH: str = "O:/RosterSystem/exports"
    AUDIT_PATH: str = "O:/RosterSystem/audit"
    SIMULATION_PATH: str = "O:/RosterSystem/simulations"

    class Config:
        env_file = ".env"

@lru_cache()
def get_settings() -> Settings:
    return Settings()
