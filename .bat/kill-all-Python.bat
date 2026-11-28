@echo off
taskkill /f /im python.exe /t >nul 2>&1
taskkill /f /im pythonw.exe /t >nul 2>&1

echo All Python processes have been terminated!
timeout /t 3
exit