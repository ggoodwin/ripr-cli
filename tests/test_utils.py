"""Tests for utility functions."""

import pytest

from ripr-cli.utils import (
    format_bytes,
    get_file_extension,
    get_url_hash,
    is_valid_url,
)


class TestUtils:
    """Test utility functions."""

    def test_is_valid_url(self) -> None:
        """Test URL validation."""
        assert is_valid_url("https://example.com")
        assert is_valid_url("http://example.com/path/to/file.jpg")
        assert not is_valid_url("not-a-url")
        assert not is_valid_url("example.com")  # Missing scheme

    def test_get_url_hash(self) -> None:
        """Test URL hashing."""
        url = "https://example.com/image.jpg"
        hash1 = get_url_hash(url)
        hash2 = get_url_hash(url)

        assert hash1 == hash2  # Same URL produces same hash
        assert len(hash1) == 8  # Default length
        assert len(get_url_hash(url, length=16)) == 16

    def test_format_bytes(self) -> None:
        """Test byte formatting."""
        assert format_bytes(0) == "0.0 B"
        assert format_bytes(1024) == "1.0 KB"
        assert format_bytes(1024 * 1024) == "1.0 MB"
        assert format_bytes(1536) == "1.5 KB"

    def test_get_file_extension(self) -> None:
        """Test file extension extraction."""
        assert get_file_extension("image.jpg") == ".jpg"
        assert get_file_extension("video.mp4") == ".mp4"
        assert get_file_extension("file.tar.gz") == ".gz"
        assert get_file_extension("noextension") == ""
        assert get_file_extension("IMAGE.PNG") == ".png"  # Lowercase
