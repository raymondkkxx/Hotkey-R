@echo off
title Terminate All Python Processes

echo Terminating all Python-related processes...
echo.

:: Kill standard Python interpreter processes and child processes
taskkill /F /IM python.exe /T >nul 2>&1
if %ERRORLEVEL% equ 0 (
    echo [TERMINATED] python.exe (Standard / Console scripts)
) else (
    echo [NOT RUNNING] python.exe
)

:: Kill windowless background Python processes
taskkill /F /IM pythonw.exe /T >nul 2>&1
if %ERRORLEVEL% equ 0 (
    echo [TERMINATED] pythonw.exe (Windowless / Background tasks)
) else (
    echo [NOT RUNNING] pythonw.exe
)

:: Kill Python Launcher processes
taskkill /F /IM py.exe /T >nul 2>&1
if %ERRORLEVEL% equ 0 (
    echo [TERMINATED] py.exe (Python Launcher)
) else (
    echo [NOT RUNNING] py.exe
)

echo.
echo Done.
pause