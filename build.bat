@echo off
REM Build script for PingApp - Windows Batch version
REM This script runs the Python build script

echo ===============================================
echo            PingApp Build Script
echo ===============================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

REM Run the Python build script
echo Running build script...
python build.py

REM Check if build was successful
if errorlevel 1 (
    echo.
    echo BUILD FAILED!
    echo Check the error messages above.
) else (
    echo.
    echo BUILD SUCCESSFUL!
    echo Your executable is in the dist/ folder.
    
    REM Optional: Open the dist folder
    if exist "dist\smPing.exe" (
        echo.
        set /p "openFolder=Open dist folder? (y/n): "
        if /i "!openFolder!"=="y" (
            explorer dist
        )
    )
)

echo.
pause