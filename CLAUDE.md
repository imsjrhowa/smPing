# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

smPing is a simple Windows GUI application that monitors network latency by pinging various DNS servers. The application displays real-time ping statistics including current, minimum, average, and maximum response times. Users can select from multiple popular DNS servers via a dropdown menu.

## Architecture

The application is a single-file Python GUI program using:
- **Tkinter with ttk** for the user interface and dropdown widget
- **ping3** library for network ping functionality
- **ctypes** for Windows-specific window styling
- **PyInstaller** for creating standalone executable

### Core Components

- `Ping.pyw` - Main application file (~100 lines)
  - GUI setup with target selection dropdown
  - Ping logic with 1-second intervals targeting selected server
  - Statistics tracking (min/avg/max) with reset on target change
  - Visual feedback (red background on timeout)
  - Windows-specific styling to disable min/max buttons
  - Support for 6 popular DNS servers

## Build System

The project uses PyInstaller to create a Windows executable:

### Build Commands
```bash
# Recommended: Using automated build script
python build.py

# Windows: Using batch file
build.bat

# Manual: Direct PyInstaller command
python -m PyInstaller --onefile --noconsole --icon=ping_app_icon.ico --add-data "ping_app_icon.ico;." --name smPing Ping.pyw
```

### Build Configuration
- `build.py` - Automated build script with error handling and cleanup
- `build.bat` - Windows batch script for easy building
- `build.txt` - Legacy build command reference
- Output: `dist/smPing.exe` (~8MB standalone executable)

## Development

### File Structure
```
PingApp/
├── Ping.pyw              # Main application source
├── ping_app_icon.ico     # Application icon
├── build.py              # Automated build script
├── build.bat             # Windows build script
├── build.txt             # Legacy build command reference
├── README.md             # Project documentation
├── CLAUDE.md             # This development guide
├── .gitignore            # Git ignore rules
├── build/                # PyInstaller build artifacts (ignored)
└── dist/                 # Final executable output (ignored)
    └── smPing.exe        # Standalone Windows executable
```

### Dependencies
- `ping3` - Network ping functionality
- `tkinter` - GUI framework (built into Python)
- `ctypes` - Windows API access (built into Python)

### Key Features
- Continuous ping monitoring (1-second intervals)
- Target selection dropdown with 6 popular DNS servers
- Real-time statistics display with reset on target change
- Visual timeout indication (red background)
- Fixed window size (220x130, non-resizable)
- No minimize/maximize buttons (Windows-specific styling)
- Bundled icon resource handling for PyInstaller

## Git Workflow

### Common Commands
```bash
# Check repository status
git status

# Build and test before committing
python build.py

# Add changes and commit
git add .
git commit -m "Description of changes"

# View commit history
git log --oneline
```

### Development Workflow
1. Make changes to source files
2. Test the application: `python Ping.pyw`
3. Build executable: `python build.py`
4. Commit changes with descriptive message
5. The build artifacts (`build/` and `dist/`) are automatically ignored

## Technical Notes

The application includes PyInstaller resource path handling (`resource_path` function) to properly locate the icon file when bundled as an executable. The Windows-specific `disable_min_max` function uses ctypes to modify window styles after GUI initialization.

Target selection uses a `PING_TARGETS` dictionary that maps friendly names to IP addresses, and the `on_target_change()` function resets statistics when switching targets.