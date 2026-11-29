@echo off
cd /d "%~dp0"

set "CLI_EXE=%~dp0src\setup-cli-core.exe"
set "CSC_EXE=C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
if not exist "%CSC_EXE%" set "CSC_EXE=C:\Windows\Microsoft.NET\Framework\v4.0.30319\csc.exe"

if not exist "%CLI_EXE%" (
    if exist "%CSC_EXE%" (
        "%CSC_EXE%" /nologo /target:exe /out:"%CLI_EXE%" /win32icon:"%~dp0src\ironman.ico" "%~dp0src\SetupCli.cs"
    )
)

"%CLI_EXE%" %*
