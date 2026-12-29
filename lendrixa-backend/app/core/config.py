"""Environment-based settings. Model approvals live in release.json, not here."""
import os
from dataclasses import dataclass
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[2]
SERVICE_NAME = "Lendrixa Credit Risk API"


@dataclass(frozen=True)
class Settings:
    environment: str = "development"
    allowed_origins: tuple[str, ...] = ()
    log_level: str = "INFO"
    artifacts_dir: Path = BACKEND_DIR / "artifacts"


def load_settings() -> Settings:
    environment = os.getenv("ENVIRONMENT", "development").strip().lower()
    default_origins = "" if environment == "production" else "http://localhost:3000"
    raw = os.getenv("ALLOWED_ORIGINS", default_origins)
    origins = tuple(o.strip().rstrip("/") for o in raw.split(",") if o.strip())
    if any("*" in o for o in origins):
        raise ValueError("ALLOWED_ORIGINS must list explicit origins; wildcards are not allowed.")
    return Settings(
        environment=environment,
        allowed_origins=origins,
        log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
    )
