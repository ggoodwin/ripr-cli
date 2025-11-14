"""Main CLI interface for Media Downloader."""

from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table
from typing_extensions import Annotated

from ripr-cli import __version__
from ripr-cli.downloader import MediaDownloader
from ripr-cli.scraper import MediaScraper

app = typer.Typer(
    name="ripr-cli",
    help="A visually appealing CLI tool for downloading media files from web locations.",
    add_completion=False,
)
console = Console()


def version_callback(value: bool) -> None:
    """Show version and exit."""
    if value:
        console.print(f"[bold blue]ripr cli[/bold blue] version [green]{__version__}[/green]")
        raise typer.Exit()


@app.callback()
def main(
    version: Annotated[
        Optional[bool],
        typer.Option("--version", "-v", callback=version_callback, is_eager=True),
    ] = None,
) -> None:
    """Media Downloader CLI."""
    pass


@app.command()
def download(
    url: Annotated[str, typer.Argument(help="URL of the web page to scrape for media")],
    output: Annotated[
        Path,
        typer.Option("--output", "-o", help="Output directory for downloaded files"),
    ] = Path("downloads"),
    media_type: Annotated[
        Optional[str],
        typer.Option(
            "--type",
            "-t",
            help="Filter by media type (image, video, audio, or all)",
        ),
    ] = "all",
    max_files: Annotated[
        Optional[int],
        typer.Option("--max", "-m", help="Maximum number of files to download"),
    ] = None,
    verbose: Annotated[
        bool,
        typer.Option("--verbose", "-V", help="Enable verbose output"),
    ] = False,
) -> None:
    """
    Download media files from a specified URL.

    Scrapes the web page for media files and downloads them to the output directory.
    """
    # Display welcome banner
    console.print(
        Panel.fit(
            f"[bold blue]Media Downloader[/bold blue]\nDownloading from: [cyan]{url}[/cyan]",
            border_style="blue",
        )
    )

    # Create output directory if it doesn't exist
    output.mkdir(parents=True, exist_ok=True)

    try:
        # Initialize scraper
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            task = progress.add_task("[cyan]Scraping URL for media files...", total=None)

            scraper = MediaScraper(url, verbose=verbose)
            media_urls = scraper.scrape(media_type=media_type or "all")

            progress.update(task, completed=True)

        if not media_urls:
            console.print("[yellow]No media files found at the specified URL.[/yellow]")
            raise typer.Exit(1)

        # Display found media
        table = Table(title="Found Media Files", show_header=True, header_style="bold magenta")
        table.add_column("Type", style="cyan")
        table.add_column("URL", style="green", overflow="fold")

        for media in media_urls[:10]:  # Show first 10
            table.add_row(media["type"], media["url"])

        if len(media_urls) > 10:
            table.add_row("...", f"and {len(media_urls) - 10} more")

        console.print(table)
        console.print(f"\n[bold]Total files found:[/bold] [green]{len(media_urls)}[/green]")

        # Limit files if max_files is set
        if max_files and max_files < len(media_urls):
            media_urls = media_urls[:max_files]
            console.print(f"[yellow]Limiting download to {max_files} files as requested.[/yellow]")

        # Download files
        downloader = MediaDownloader(output_dir=output, verbose=verbose)
        downloaded = downloader.download_all(media_urls)

        # Display summary
        console.print(
            Panel.fit(
                f"[bold green]Successfully downloaded {downloaded} file(s)[/bold green]\n"
                f"Output directory: [cyan]{output.absolute()}[/cyan]",
                border_style="green",
            )
        )

    except KeyboardInterrupt:
        console.print("\n[yellow]Download cancelled by user.[/yellow]")
        raise typer.Exit(130)
    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] {str(e)}")
        if verbose:
            console.print_exception()
        raise typer.Exit(1)


@app.command()
def list_media(
    url: Annotated[str, typer.Argument(help="URL of the web page to scrape for media")],
    media_type: Annotated[
        Optional[str],
        typer.Option(
            "--type",
            "-t",
            help="Filter by media type (image, video, audio, or all)",
        ),
    ] = "all",
) -> None:
    """
    List all media files found at a URL without downloading.
    """
    console.print(f"[bold blue]Scanning:[/bold blue] [cyan]{url}[/cyan]\n")

    try:
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            task = progress.add_task("[cyan]Scraping URL for media files...", total=None)

            scraper = MediaScraper(url)
            media_urls = scraper.scrape(media_type=media_type or "all")

            progress.update(task, completed=True)

        if not media_urls:
            console.print("[yellow]No media files found at the specified URL.[/yellow]")
            return

        # Display all found media
        table = Table(title="Found Media Files", show_header=True, header_style="bold magenta")
        table.add_column("#", style="dim", width=4)
        table.add_column("Type", style="cyan", width=10)
        table.add_column("URL", style="green", overflow="fold")

        for idx, media in enumerate(media_urls, 1):
            table.add_row(str(idx), media["type"], media["url"])

        console.print(table)
        console.print(f"\n[bold]Total files found:[/bold] [green]{len(media_urls)}[/green]")

    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] {str(e)}")
        raise typer.Exit(1)


if __name__ == "__main__":
    app()
