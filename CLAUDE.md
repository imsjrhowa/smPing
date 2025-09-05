# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

PingApp is a simple Windows GUI application that monitors network latency by continuously pinging Google's DNS server (8.8.8.8). The application displays real-time ping statistics including current, minimum, average, and maximum response times.

## Architecture

The application is a single-file Python GUI program using:
- **Tkinter** for the user interface
- **ping3** library for network ping functionality
- **ctypes** for Windows-specific window styling
- **PyInstaller** for creating standalone executable

### Core Components

- `Ping.pyw` - Main application file (71 lines)
  - GUI setup and event loop
  - Ping logic with 1-second intervals
  - Statistics tracking (min/avg/max)
  - Visual feedback (red background on timeout)
  - Windows-specific styling to disable min/max buttons

## Build System

The project uses PyInstaller to create a Windows executable:

### Build Commands
```bash
# Using the build script
python -m PyInstaller --onefile --noconsole --icon=ping_app_icon.ico --add-data "ping_app_icon.ico;." Ping.pyw

# Or using the spec file
python -m PyInstaller ping.spec
```

### Build Configuration
- `ping.spec` - PyInstaller specification file
- `build.txt` - Contains the PyInstaller command
- Output: `dist/ping.exe` (single executable file)

## Development

### File Structure
```
PingApp/
├── Ping.pyw              # Main application source
├── ping.spec             # PyInstaller spec file
├── build.txt             # Build command reference
├── ping_app_icon.ico     # Application icon
├── build/                # PyInstaller build artifacts
└── dist/                 # Final executable output
    └── ping.exe          # Standalone Windows executable
```

### Dependencies
- `ping3` - Network ping functionality
- `tkinter` - GUI framework (built into Python)
- `ctypes` - Windows API access (built into Python)

### Key Features
- Continuous ping monitoring (1-second intervals)
- Real-time statistics display
- Visual timeout indication (red background)
- Fixed window size (220x100, non-resizable)
- No minimize/maximize buttons (Windows-specific styling)
- Bundled icon resource handling for PyInstaller

## Technical Notes

The application includes PyInstaller resource path handling (`resource_path` function) to properly locate the icon file when bundled as an executable. The Windows-specific `disable_min_max` function uses ctypes to modify window styles after GUI initialization.