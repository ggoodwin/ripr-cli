"""Media file downloader with progress tracking."""

import hashlib
from pathlib import Path
from urllib.parse import urlparse

import httpx
from rich.console import Console
from rich.progress import (
    BarColumn,
    DownloadColumn,
    Progress,
    TaskID,
    TextColumn,
    TimeRemainingColumn,
    TransferSpeedColumn,
)

console = Console()


class MediaDownloader:
    """Download media files with progress tracking."""

    def __init__(self, output_dir: Path, verbose: bool = False) -> None:
        """
        Initialize the media downloader.

        Args:
            output_dir: Directory to save downloaded files
            verbose: Enable verbose logging
        """
        self.output_dir = output_dir
        self.verbose = verbose
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def _get_filename(self, url: str) -> str:
        """
        Extract filename from URL or generate one.

        Args:
            url: The media URL

        Returns:
            A valid filename
        """
        parsed = urlparse(url)
        path = parsed.path

        # Get filename from path
        if path and "/" in path:
            filename = path.rsplit("/", 1)[1]
            # Remove query parameters
            if "?" in filename:
                filename = filename.split("?")[0]
            if filename:
                return filename

        # Generate filename from URL hash if no valid filename found
        url_hash = hashlib.md5(url.encode()).hexdigest()[:8]
        return f"media_{url_hash}"

    def _sanitize_filename(self, filename: str) -> str:
        """
        Sanitize filename to remove invalid characters.

        Args:
            filename: The original filename

        Returns:
            A sanitized filename
        """
        # Replace invalid characters
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            filename = filename.replace(char, "_")

        # Limit length
        name, ext = filename.rsplit(".", 1) if "." in filename else (filename, "")
        if len(name) > 200:
            name = name[:200]

        return f"{name}.{ext}" if ext else name

    def download_file(
        self, url: str, progress: Progress | None = None, task: TaskID | None = None
    ) -> Path | None:
        """
        Download a single file.

        Args:
            url: The URL to download
            progress: Optional Rich Progress instance
            task: Optional Rich Progress task ID

        Returns:
            Path to downloaded file or None if failed
        """
        try:
            filename = self._sanitize_filename(self._get_filename(url))
            output_path = self.output_dir / filename

            # Check if file already exists
            if output_path.exists():
                if self.verbose:
                    console.print(f"[yellow]Skipping (exists): {filename}[/yellow]")
                return output_path

            # Download with streaming
            with httpx.Client(timeout=60.0, follow_redirects=True) as client:
                with client.stream("GET", url) as response:
                    response.raise_for_status()

                    total = int(response.headers.get("content-length", 0))

                    if progress and task:
                        progress.update(task, total=total)

                    with open(output_path, "wb") as f:
                        for chunk in response.iter_bytes(chunk_size=8192):
                            f.write(chunk)
                            if progress and task:
                                progress.update(task, advance=len(chunk))

            if self.verbose:
                console.print(f"[green]Downloaded: {filename}[/green]")

            return output_path

        except httpx.HTTPError as e:
            if self.verbose:
                console.print(f"[red]Failed to download {url}: {e}[/red]")
            return None
        except Exception as e:
            if self.verbose:
                console.print(f"[red]Error downloading {url}: {e}[/red]")
            return None

    def download_all(self, media_urls: list[dict[str, str]]) -> int:
        """
        Download all media files with progress tracking.

        Args:
            media_urls: List of media dictionaries with 'url' and 'type' keys

        Returns:
            Number of successfully downloaded files
        """
        if not media_urls:
            return 0

        downloaded_count = 0

        with Progress(
            TextColumn("[bold blue]{task.fields[filename]}", justify="right"),
            BarColumn(bar_width=None),
            "[progress.percentage]{task.percentage:>3.1f}%",
            "•",
            DownloadColumn(),
            "•",
            TransferSpeedColumn(),
            "•",
            TimeRemainingColumn(),
            console=console,
        ) as progress:
            for media in media_urls:
                url = media["url"]
                filename = self._sanitize_filename(self._get_filename(url))

                task = progress.add_task(
                    "download",
                    filename=filename,
                    total=None,
                )

                result = self.download_file(url, progress, task)

                if result:
                    downloaded_count += 1

                progress.remove_task(task)

        return downloaded_count
