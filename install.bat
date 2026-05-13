@echo off
REM Installation script for Agentic Campaign Optimization Engine
REM This script installs all required dependencies

echo ================================
echo Installing Dependencies...
echo ================================

REM Try to find Python
where python.exe >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    echo Found Python in PATH
    python.exe -m pip install --upgrade pip
    python.exe -m pip install -r requirements.txt
) else (
    REM Try py launcher
    where py.exe >nul 2>nul
    if %ERRORLEVEL% EQU 0 (
        echo Found Python via py launcher
        py -m pip install --upgrade pip
        py -m pip install -r requirements.txt
    ) else (
        echo ERROR: Python is not installed or not in PATH
        echo Please install Python 3.8+ from https://www.python.org
        pause
        exit /b 1
    )
)

echo ================================
echo Installation Complete!
echo ================================
echo.
echo To run the application, execute:
echo   streamlit run main.py
echo.
pause
