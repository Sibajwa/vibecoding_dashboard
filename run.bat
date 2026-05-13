@echo off
REM Run script for Agentic Campaign Optimization Engine

echo Starting Agentic Campaign Optimization Engine...
echo.

REM Try to find Python
where streamlit.exe >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    streamlit run main.py
) else (
    echo Streamlit not found in PATH
    echo Please run install.bat first to install dependencies
    echo.
    pause
    exit /b 1
)
