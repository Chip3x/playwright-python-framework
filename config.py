import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv(".env.py")


def _get_bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _get_int(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None:
        return default
    return int(value)


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv("BASE_URL", "https://www.saucedemo.com/")
    headless: bool = _get_bool("HEADLESS", default=False)
    browser: str = os.getenv("BROWSER", "chromium")
    timeout: int = _get_int("TIMEOUT", default=20000)


settings = Settings()
