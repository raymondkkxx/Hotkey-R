@echo off
setlocal enabledelayedexpansion

:: Navigate to the current script directory
cd /d "%~dp0"

:: Initialize target interpreter
set "PYTHON_EXE="

:: 1. Check local virtual environment if present
if exist "venv\Scripts\pythonw.exe" (
    set "PYTHON_EXE=%~dp0venv\Scripts\pythonw.exe"
) else if exist "venv\Scripts\python.exe" (
    set "PYTHON_EXE=%~dp0venv\Scripts\python.exe"
)

:: 2. Fall back to system-wide Python
if not defined PYTHON_EXE (
    where pythonw >nul 2>nul
    if !errorlevel! equ 0 (
        set "PYTHON_EXE=pythonw"
    ) else (
        where python >nul 2>nul
        if !errorlevel! equ 0 (
            set "PYTHON_EXE=python"
        )
    )
)

:: 3. Terminate if no Python runtime is located
if not defined PYTHON_EXE (
    mshta vbscript:Execute("msgbox ""Python runtime not found in PATH or venv."", 16, ""Execution Error"":close")
    exit /b 1
)

:: 4. Launch script in background
start "" "%PYTHON_EXE%" "%~dp0make_shortcut.py"
exit /b 0