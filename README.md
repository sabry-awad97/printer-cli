# Printer Manager CLI

A command-line tool for managing Windows printers with an interactive interface. Easily view and remove installed printers through a beautiful terminal UI.

## Features

- 🖨️ **List all installed printers** - View all printers with a clean table interface
- 🗑️ **Remove printers safely** - Interactive removal with confirmation prompts
- 🎨 **Rich terminal UI** - Beautiful colored output and tables
- ⚡ **Interactive workflow** - User-friendly prompts and navigation

## Requirements

- Windows operating system
- Python 3.13 or higher
- Administrator privileges (recommended for printer management)

## Installation

1. Clone or download this repository
2. Install dependencies using uv (recommended) or pip:

```bash
# Using uv (recommended)
uv sync

# Or using pip
pip install -r requirements.txt
```

## Dependencies

- `wmi` - Windows Management Instrumentation for printer access
- `rich` - Beautiful terminal formatting and tables
- `pywin32` - Windows API access

## Usage

Run the application:

```bash
python main.py
```

### Interactive Menu

1. The tool displays all installed printers in a numbered table
2. Enter the printer index number to select a printer for removal
3. Confirm the removal when prompted
4. Type 'q' to quit the application

## Safety Features

- **Confirmation prompts** - Always asks for confirmation before removing printers
- **Input validation** - Validates user input to prevent errors
- **Error handling** - Graceful error messages for failed operations

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues and enhancement requests!