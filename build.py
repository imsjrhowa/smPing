#!/usr/bin/env python3
"""
Build script for PingApp - Creates a standalone Windows executable
"""

import os
import sys
import shutil
import subprocess
import time
from pathlib import Path

def print_status(message):
    """Print status message with timestamp"""
    timestamp = time.strftime("%H:%M:%S")
    print(f"[{timestamp}] {message}")

def check_requirements():
    """Check if required files and dependencies exist"""
    print_status("Checking build requirements...")
    
    required_files = ["Ping.pyw", "ping_app_icon.ico"]
    missing_files = []
    
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ Missing required files: {', '.join(missing_files)}")
        return False
    
    # Check if PyInstaller is installed
    try:
        subprocess.run([sys.executable, "-m", "PyInstaller", "--version"], 
                      check=True, capture_output=True)
        print_status("PyInstaller found")
    except subprocess.CalledProcessError:
        print("❌ PyInstaller not installed. Install with: pip install pyinstaller")
        return False
    
    print_status("All requirements satisfied")
    return True

def cleanup_build_dirs():
    """Clean up previous build artifacts"""
    print_status("Cleaning up previous build artifacts...")
    
    dirs_to_clean = ["build", "dist", "__pycache__"]
    files_to_clean = ["ping.spec"]
    
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print_status(f"Removed {dir_name}/")
    
    for file_name in files_to_clean:
        if os.path.exists(file_name) and file_name != "ping.spec":
            os.remove(file_name)
            print_status(f"Removed {file_name}")

def build_executable():
    """Build the executable using PyInstaller"""
    print_status("Building executable with PyInstaller...")
    
    # PyInstaller command from build.txt but updated for Ping.pyw
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--noconsole", 
        "--icon=ping_app_icon.ico",
        "--add-data", "ping_app_icon.ico;.",
        "--name", "smPing",
        "Ping.pyw"
    ]
    
    print_status(f"Running: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print_status("Build completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed with exit code {e.returncode}")
        print("STDOUT:", e.stdout)
        print("STDERR:", e.stderr)
        return False

def verify_build():
    """Verify the built executable exists and get its size"""
    exe_path = Path("dist/smPing.exe")
    
    if not exe_path.exists():
        print("❌ Built executable not found at dist/smPing.exe")
        return False
    
    file_size = exe_path.stat().st_size
    size_mb = file_size / (1024 * 1024)
    
    print_status("Executable built successfully:")
    print(f"   Location: {exe_path.absolute()}")
    print(f"   Size: {size_mb:.1f} MB ({file_size:,} bytes)")
    
    return True

def create_release_info():
    """Create a simple release info file"""
    info_path = Path("dist/BUILD_INFO.txt")
    
    with open(info_path, "w") as f:
        f.write(f"PingApp Build Information\n")
        f.write(f"========================\n")
        f.write(f"Build Date: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Python Version: {sys.version}\n")
        f.write(f"Platform: {sys.platform}\n")
        f.write(f"\nExecutable: smPing.exe\n")
        f.write(f"Source File: Ping.pyw\n")
        f.write(f"Icon: ping_app_icon.ico\n")
    
    print_status(f"Created build info at {info_path}")

def main():
    """Main build process"""
    print("=" * 50)
    print("PingApp Build Script")
    print("=" * 50)
    
    # Change to script directory
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    print_status(f"Working directory: {script_dir.absolute()}")
    
    # Step 1: Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Step 2: Clean up previous builds
    cleanup_build_dirs()
    
    # Step 3: Build executable
    if not build_executable():
        print("❌ Build process failed!")
        sys.exit(1)
    
    # Step 4: Verify build
    if not verify_build():
        print("❌ Build verification failed!")
        sys.exit(1)
    
    # Step 5: Create release info
    create_release_info()
    
    print("\n" + "=" * 50)
    print("Build completed successfully!")
    print("=" * 50)
    print("Your executable is ready at: dist/smPing.exe")
    print("You can now distribute this file as a standalone application")
    
if __name__ == "__main__":
    main()