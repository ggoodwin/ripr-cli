"""Configuration management for Media Downloader."""

from pathlib import Path
from typing import Any

DEFAULT_OUTPUT_DIR = Path("downloads")
DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
)
DEFAULT_TIMEOUT = 30.0
DEFAULT_MAX_RETRIES = 3
DEFAULT_CHUNK_SIZE = 8192

# Supported media types
MEDIA_TYPES = ["image", "video", "audio", "all"]


class Config:
    """Configuration settings for the downloader."""

    def __init__(self) -> None:
        """Initialize configuration with defaults."""
        self.output_dir = DEFAULT_OUTPUT_DIR
        self.user_agent = DEFAULT_USER_AGENT
        self.timeout = DEFAULT_TIMEOUT
        self.max_retries = DEFAULT_MAX_RETRIES
        self.chunk_size = DEFAULT_CHUNK_SIZE

    def update(self, **kwargs: Any) -> None:
        """
        Update configuration values.

        Args:
            **kwargs: Configuration key-value pairs
        """
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)


# Global configuration instance
config = Config()
