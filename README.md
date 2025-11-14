# ripr cli (Python Version)

:warning: This project is actively maintained. But... The main project, https://github.com/ggoodwin/ripr, contains a built in TypeScript based CLI tool with feature parity. This repo is designed for those who want to only use the CLI, or prefer to customize their CLIs with Python.

A visually appealing CLI tool for downloading media files from web locations. Built with Python 3.10+, featuring a beautiful terminal interface powered by Rich and Typer.

## Features

- **Beautiful CLI Interface**: Powered by Rich for stunning terminal output
- **Multi-format Support**: Download images, videos, and audio files
- **Progress Tracking**: Real-time download progress with speed indicators
- **Smart Scraping**: Automatically detects and extracts media from web pages
- **Flexible Filtering**: Filter by media type (image, video, audio)
- **Easy Distribution**: Build standalone binaries with PyInstaller

## Installation

### From Source

1. Clone the repository:
```bash
git clone https://github.com/ggoodwin/ripr-cli.git
cd ripr-cli
```

2. Quickly setup the dev environment:

```bash
chmod +x ./scripts/init.sh
./scripts/init.sh
```

<details>
  <summary> <samp>&#9776; Manual Setup</samp></summary>
  <p>
    3. Setup environment manually:
      
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
    
    4. Install dependencies manually:
    ```bash
    pip install -r requirements.txt
    ```
    
    5. Install in development mode manually:
    ```bash
    pip install -e .
    ```
    
    ### For Development
    
    Install development dependencies:
    ```bash
    pip install -r requirements-dev.txt
    ```
  </p>
</details>

## Usage

### Download Media Files

Download all media files from a URL:
```bash
ripr download https://example.com
```

Download to a specific directory:
```bash
ripr download https://example.com --output ./my-downloads
```

Download only images:
```bash
ripr download https://example.com --type image
```

Limit the number of files:
```bash
ripr download https://example.com --max 10
```

Enable verbose output:
```bash
ripr download https://example.com --verbose
```

### List Media Files

List all media files without downloading:
```bash
ripr list-media https://example.com
```

Filter by type:
```bash
ripr list-media https://example.com --type video
```

### Version Information

```bash
ripr --version
```

## Command Reference

### `download`

Download media files from a specified URL.

**Arguments:**
- `URL` - The web page URL to scrape for media

**Options:**
- `-o, --output PATH` - Output directory (default: `downloads/`)
- `-t, --type TEXT` - Filter by media type: image, video, audio, or all (default: `all`)
- `-m, --max INTEGER` - Maximum number of files to download
- `-V, --verbose` - Enable verbose output

### `list-media`

List all media files found at a URL without downloading.

**Arguments:**
- `URL` - The web page URL to scrape for media

**Options:**
- `-t, --type TEXT` - Filter by media type: image, video, audio, or all (default: `all`)

## Building a Binary

Automatic Method

```bash
chmod +x scripts/create-binary.sh
./scripts/create-binary.sh
```

<details>
  <summary> <samp>&#9776; Manual Method</samp></summary>
  <p>
    ```bash
    # Install PyInstaller
    pip install pyinstaller
    
    # Build the binary
    pyinstaller --onefile --name ripr ripr-cli/cli.py
    
    # The binary will be in the dist/ directory
    ./dist/ripr --version
    ```
  </p>
</details>

## Development

### Running Tests

Automatic Method

```bash
chmod +x ./scripts/test.sh
./scripts/test.sh
```

<details>
  <summary> <samp>&#9776; Manual Method</samp></summary>
  <p>
    ```bash
    pytest
    ```
    
    ### Code Formatting
    
    ```bash
    black ripr-cli/
    ```
    
    ### Linting
    
    ```bash
    ruff check ripr-cli/
    ```
    
    ### Type Checking
    
    ```bash
    mypy ripr-cli/
    ```
  </p>
</details>

## Project Structure

```
ripr-cli/
├── ripr-cli/       # Main package
│   ├── __init__.py        # Package initialization
│   ├── cli.py             # CLI interface
│   ├── downloader.py      # Download logic
│   ├── scraper.py         # Web scraping logic
│   ├── config.py          # Configuration management
│   └── utils.py           # Utility functions
├── tests/                  # Test suite
├── docs/                   # Documentation
├── pyproject.toml         # Project configuration
├── requirements.txt       # Production dependencies
├── requirements-dev.txt   # Development dependencies
└── README.md              # This file
```

## Supported Media Types

### Images
`.jpg`, `.jpeg`, `.png`, `.gif`, `.webp`, `.svg`, `.bmp`, `.ico`

### Videos
`.mp4`, `.webm`, `.ogg`, `.avi`, `.mov`, `.mkv`, `.flv`, `.wmv`

### Audio
`.mp3`, `.wav`, `.ogg`, `.m4a`, `.flac`, `.aac`, `.wma`

## Requirements

- Python 3.10 or higher
- See `requirements.txt` for package dependencies

## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

Greg Goodwin <me@ggn.dev>
