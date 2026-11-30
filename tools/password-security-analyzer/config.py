"""Application configuration."""
from dataclasses import dataclass
from pathlib import Path

APP_NAME = "PASSWORD SECURITY ANALYZER ULTIMATE PRO"
APP_VERSION = "1.0.0"
REPORT_DIR = Path.home() / ".password_security_analyzer" / "reports"

@dataclass(frozen=True)
class AppConfig:
    offline_mode: bool = True
    max_password_length: int = 4096
    min_generated_length: int = 16
    max_generated_length: int = 128
    default_hash: str = "sha256"

DEFAULT_CONFIG = AppConfig()
