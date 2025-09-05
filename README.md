# smPing - Simple Network Ping Monitor

A lightweight Windows GUI application for monitoring network latency by pinging various DNS servers. Built with Python and Tkinter, packaged as a standalone executable.

## Features

- **Real-time ping monitoring** - Continuous ping with 1-second intervals
- **Multiple target selection** - Choose from popular DNS servers:
  - Google DNS (8.8.8.8)
  - Cloudflare DNS (1.1.1.1)
  - Quad9 DNS (9.9.9.9)
  - OpenDNS (208.67.222.222)
  - Google Secondary (8.8.4.4)
  - Cloudflare Secondary (1.0.0.1)
- **Live statistics** - Min, Max, and Average response times
- **Visual feedback** - Red background indicates connection timeouts
- **Compact design** - Fixed 220x130 window, always visible

## Screenshots

The application displays current ping time and statistics in a clean, minimal interface with a dropdown to select different ping targets.

## Download

Download the latest release from the [releases page](../../releases) - no Python installation required!

## Building from Source

### Prerequisites
- Python 3.7+
- PyInstaller (`pip install pyinstaller`)

### Build Instructions

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd PingApp
   ```

2. Build the executable:
   ```bash
   # Using Python build script (recommended)
   python build.py
   
   # Or using Windows batch file
   build.bat
   ```

3. Find your executable in `dist/smPing.exe`

### Manual Build
```bash
python -m PyInstaller --onefile --noconsole --icon=ping_app_icon.ico --add-data "ping_app_icon.ico;." --name smPing Ping.pyw
```

## Development

### Project Structure
```
PingApp/
├── Ping.pyw              # Main application source
├── ping_app_icon.ico     # Application icon
├── build.py              # Automated build script
├── build.bat             # Windows build script
├── CLAUDE.md             # Development guide
└── README.md             # This file
```

### Dependencies
- `ping3` - Network ping functionality
- `tkinter` - GUI framework (built into Python)

### Running from Source
```bash
python Ping.pyw
```

## Technical Details

- **Platform**: Windows (uses Windows-specific styling)
- **Language**: Python 3.x
- **GUI Framework**: Tkinter with ttk widgets
- **Packaging**: PyInstaller for standalone distribution
- **Size**: ~8MB executable (includes Python runtime)

## Version History

### v1.1
- Added target selection dropdown
- Support for multiple DNS servers
- Improved visual feedback

### v1.0
- Initial release
- Basic ping monitoring
- Statistics tracking
- Windows GUI

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

If you encounter any issues or have suggestions for improvements, please open an issue on GitHub.