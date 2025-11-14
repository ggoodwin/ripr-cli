"""Web scraper for extracting media URLs from web pages."""

# from typing import Any
from urllib.parse import urljoin, urlparse

import httpx
from bs4 import BeautifulSoup
from rich.console import Console

console = Console()


class MediaScraper:
    """Scrape media files from web pages."""

    # Common media file extensions
    IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp", ".ico"}
    VIDEO_EXTENSIONS = {".mp4", ".webm", ".ogg", ".avi", ".mov", ".mkv", ".flv", ".wmv"}
    AUDIO_EXTENSIONS = {".mp3", ".wav", ".ogg", ".m4a", ".flac", ".aac", ".wma"}

    def __init__(self, base_url: str, verbose: bool = False) -> None:
        """
        Initialize the media scraper.

        Args:
            base_url: The base URL to scrape
            verbose: Enable verbose logging
        """
        self.base_url = base_url
        self.verbose = verbose
        self.session = httpx.Client(
            timeout=30.0,
            follow_redirects=True,
            headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"},
        )

    def _get_extension(self, url: str) -> str:
        """Extract file extension from URL."""
        parsed = urlparse(url)
        path = parsed.path.lower()
        # Handle query parameters
        if "?" in path:
            path = path.split("?")[0]
        # Get extension
        if "." in path:
            return "." + path.rsplit(".", 1)[1]
        return ""

    def _classify_media(self, url: str) -> str | None:
        """
        Classify media type based on URL extension.

        Args:
            url: The media URL

        Returns:
            Media type (image, video, audio) or None
        """
        ext = self._get_extension(url)

        if ext in self.IMAGE_EXTENSIONS:
            return "image"
        elif ext in self.VIDEO_EXTENSIONS:
            return "video"
        elif ext in self.AUDIO_EXTENSIONS:
            return "audio"
        return None

    def _extract_from_tags(self, soup: BeautifulSoup) -> list[dict[str, str]]:
        """
        Extract media URLs from HTML tags.

        Args:
            soup: BeautifulSoup parsed HTML

        Returns:
            List of media dictionaries with 'url' and 'type' keys
        """
        media_files = []

        # Extract images
        for img in soup.find_all("img"):
            src = img.get("src") or img.get("data-src")
            if src:
                full_url = urljoin(self.base_url, str(src))
                if self._classify_media(full_url) == "image":
                    media_files.append({"url": full_url, "type": "image"})
                    if self.verbose:
                        console.print(f"[dim]Found image: {full_url}[/dim]")

        # Extract videos
        for video in soup.find_all(["video", "source"]):
            src = video.get("src")
            if src:
                full_url = urljoin(self.base_url, str(src))
                if self._classify_media(full_url) == "video":
                    media_files.append({"url": full_url, "type": "video"})
                    if self.verbose:
                        console.print(f"[dim]Found video: {full_url}[/dim]")

        # Extract audio
        for audio in soup.find_all(["audio", "source"]):
            src = audio.get("src")
            if src:
                full_url = urljoin(self.base_url, str(src))
                if self._classify_media(full_url) == "audio":
                    media_files.append({"url": full_url, "type": "audio"})
                    if self.verbose:
                        console.print(f"[dim]Found audio: {full_url}[/dim]")

        # Extract from anchor tags with media extensions
        for link in soup.find_all("a"):
            href = link.get("href")
            if href:
                full_url = urljoin(self.base_url, str(href))
                media_type = self._classify_media(full_url)
                if media_type:
                    media_files.append({"url": full_url, "type": media_type})
                    if self.verbose:
                        console.print(f"[dim]Found {media_type} link: {full_url}[/dim]")

        return media_files

    def scrape(self, media_type: str = "all") -> list[dict[str, str]]:
        """
        Scrape the URL for media files.

        Args:
            media_type: Filter by media type (image, video, audio, or all)

        Returns:
            List of media dictionaries with 'url' and 'type' keys

        Raises:
            httpx.HTTPError: If the request fails
        """
        if self.verbose:
            console.print(f"[dim]Fetching: {self.base_url}[/dim]")

        response = self.session.get(self.base_url)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, "lxml")
        media_files = self._extract_from_tags(soup)

        # Remove duplicates while preserving order
        seen = set()
        unique_media = []
        for media in media_files:
            if media["url"] not in seen:
                seen.add(media["url"])
                unique_media.append(media)

        # Filter by media type if specified
        if media_type != "all":
            unique_media = [m for m in unique_media if m["type"] == media_type]

        return unique_media

    def __del__(self) -> None:
        """Clean up the HTTP session."""
        if hasattr(self, "session"):
            self.session.close()
