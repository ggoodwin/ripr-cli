"""Utility functions for Media Downloader."""

import hashlib
from pathlib import Path

# from typing import Any
# from this import s
from urllib.parse import urlparse


def is_valid_url(url: str) -> bool:
    """
    Check if a URL is valid.

    Args:
        url: The URL to validate

    Returns:
        True if valid, False otherwise
    """
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except Exception:
        return False


def get_url_hash(url: str, length: int = 8) -> str:
    """
    Generate a hash from a URL.

    Args:
        url: The URL to hash
        length: Length of the hash to return

    Returns:
        Hexadecimal hash string
    """
    return hashlib.md5(url.encode()).hexdigest()[:length]


def format_bytes(bytes_count: int) -> str:
    """
    Format bytes into human-readable string.

    Args:
        bytes_count: Number of bytes

    Returns:
        Formatted string (e.g., "1.5 MB")
    """
    size = float(bytes_count)
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024.0:
            return f"{size:.1f} {unit}"
        size /= 1024.0
    return f"{size:.1f} PB"


def ensure_directory(path: Path) -> Path:
    """
    Ensure a directory exists, create if it doesn't.

    Args:
        path: Path to the directory

    Returns:
        The path object
    """
    path.mkdir(parents=True, exist_ok=True)
    return path


def get_file_extension(filename: str) -> str:
    """
    Get file extension from filename.

    Args:
        filename: The filename

    Returns:
        File extension including the dot, or empty string
    """
    if "." in filename:
        return "." + filename.rsplit(".", 1)[1].lower()
    return ""
