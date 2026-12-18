@echo off
setlocal EnableExtensions EnableDelayedExpansion
title Local Git One-Click Commit Tool
chcp 65001 >nul 2>&1

:: 1. Resolve Default Path and Project Name (Two levels up from script)
for %%I in ("%~dp0..\..") do (
    set "DEFAULT_DIR=%%~fI"
    set "DEFAULT_PROJ=%%~nxI"
)
if not defined DEFAULT_PROJ set "DEFAULT_PROJ=!DEFAULT_DIR!"

echo ======================================================
echo            Local Git One-Click Commit Tool
echo ======================================================
echo.

:: 2. Verify Git Installation
where git >nul 2>&1
if errorlevel 1 goto :ERR_NO_GIT

:: 3. Workspace Configuration
echo [1/4] Workspace Configuration
echo Default Directory : !DEFAULT_DIR!
set "TARGET_DIR="
set /p "TARGET_DIR=Enter base directory path [Press ENTER for default]: "
if defined TARGET_DIR set "TARGET_DIR=!TARGET_DIR:"=!"
if not defined TARGET_DIR set "TARGET_DIR=!DEFAULT_DIR!"

:: Normalize Base Directory and Strip Trailing Backslash (except drive root)
for %%I in ("!TARGET_DIR!") do set "TARGET_DIR=%%~fI"
if "!TARGET_DIR:~-1!"=="\" (
    if not "!TARGET_DIR:~-2!"==":\" set "TARGET_DIR=!TARGET_DIR:~0,-1!"
)

echo Default Project   : !DEFAULT_PROJ!
set "TARGET_PROJ="
set /p "TARGET_PROJ=Enter project folder name [Press ENTER for default]: "
if defined TARGET_PROJ set "TARGET_PROJ=!TARGET_PROJ:"=!"
if not defined TARGET_PROJ set "TARGET_PROJ=!DEFAULT_PROJ!"

:: Smart Path Resolution (Avoid duplicate project folder nesting)
set "FULL_PATH=!TARGET_DIR!\!TARGET_PROJ!"
if "!TARGET_DIR:~-1!"=="\" set "FULL_PATH=!TARGET_DIR!!TARGET_PROJ!"
if exist "!FULL_PATH!" goto :PATH_OK

for %%P in ("!TARGET_DIR!") do set "CUR_FOLDER=%%~nxP"
if /i "!CUR_FOLDER!"=="!TARGET_PROJ!" set "FULL_PATH=!TARGET_DIR!"
set "CHECK_GIT=!TARGET_DIR!\.git"
if "!TARGET_DIR:~-1!"=="\" set "CHECK_GIT=!TARGET_DIR!.git"
if exist "!CHECK_GIT!" set "FULL_PATH=!TARGET_DIR!"

:PATH_OK
if not exist "!FULL_PATH!" goto :ERR_NO_DIR

cd /d "!FULL_PATH!" 2>nul
if errorlevel 1 goto :ERR_ACCESS_DIR

:: Verify Git Workspace
git rev-parse --is-inside-work-tree >nul 2>&1
if errorlevel 1 goto :ERR_NOT_GIT

git config core.quotepath false
echo.
echo Active Directory  : !FULL_PATH!
echo ======================================================
echo.

:: 4. Automatic Branch Detection (No remote origin required)
echo [2/4] Branch Detection
set "LOCAL_BRANCH="
for /f "delims=" %%B in ('git branch --show-current 2^>nul') do set "LOCAL_BRANCH=%%B"
if not defined LOCAL_BRANCH (
    for /f "delims=" %%B in ('git symbolic-ref --short HEAD 2^>nul') do set "LOCAL_BRANCH=%%B"
)
if not defined LOCAL_BRANCH goto :ERR_DETACHED_HEAD

set "ORIGIN_URL="
for /f "delims=" %%U in ('git remote get-url origin 2^>nul') do set "ORIGIN_URL=%%U"

echo.
echo ======================================================
echo [LOCAL REPO INFO]
echo   Current Local Branch : !LOCAL_BRANCH!
echo   Mode                 : Local commit only ^(no pull/push^)
if defined ORIGIN_URL (
    echo   Remote 'origin'      : !ORIGIN_URL! ^(ignored^)
) else (
    echo   Remote 'origin'      : ^(none^)
)
echo ======================================================
echo.

:: 5. Stage Working Tree
echo [3/4] Staging Project Changes...
git add -A :/
if errorlevel 1 goto :ERR_STAGE_FAIL

echo ------------------ STAGED FILES ------------------
git status --short
echo --------------------------------------------------

:: 6. Commit Changes
echo.
echo [4/4] Commit Changes...
set "HAS_CHANGES=0"
for /f "delims=" %%S in ('git status --porcelain 2^>nul') do set "HAS_CHANGES=1"

if "!HAS_CHANGES!"=="0" (
    echo [INFO] Working tree clean. No new changes to commit.
    goto :SHOW_CLEAN
)

:: Verify Git User Identity before committing
set "GIT_USER_NAME="
set "GIT_USER_EMAIL="
for /f "delims=" %%N in ('git config --get user.name 2^>nul') do set "GIT_USER_NAME=%%N"
for /f "delims=" %%E in ('git config --get user.email 2^>nul') do set "GIT_USER_EMAIL=%%E"
if not defined GIT_USER_NAME goto :ERR_USER_CONFIG
if not defined GIT_USER_EMAIL goto :ERR_USER_CONFIG

set "COMMIT_MSG="
set /p "COMMIT_MSG=Enter commit message [Press ENTER for 'Update files']: "
if defined COMMIT_MSG set "COMMIT_MSG=!COMMIT_MSG:"=!"
if not defined COMMIT_MSG set "COMMIT_MSG=Update files"

git commit -m "!COMMIT_MSG!"
if errorlevel 1 goto :ERR_COMMIT_FAIL

echo.
echo ======================================================
echo [SUCCESS] Local commit completed.
echo   Branch : !LOCAL_BRANCH!
echo ------------------ LATEST COMMIT -------------------
git log -1 --oneline
echo ----------------------------------------------------
echo ======================================================
goto :FINISH

:SHOW_CLEAN
echo.
echo ======================================================
echo [INFO] Repository is already clean on '!LOCAL_BRANCH!'.
git rev-parse --verify HEAD >nul 2>&1
if not errorlevel 1 (
    echo ------------------ LATEST COMMIT -------------------
    git log -1 --oneline
    echo ----------------------------------------------------
)
echo ======================================================
goto :FINISH

:: --- Error Handlers ---

:ERR_NO_GIT
echo [ERROR] Git is not installed or not added to system PATH.
goto :SCRIPT_FAIL

:ERR_NO_DIR
echo [ERROR] Target directory not found: !FULL_PATH!
goto :SCRIPT_FAIL

:ERR_ACCESS_DIR
echo [ERROR] Failed to access directory: !FULL_PATH!
goto :SCRIPT_FAIL

:ERR_NOT_GIT
echo [ERROR] The directory is not a valid Git repository: !FULL_PATH!
goto :SCRIPT_FAIL

:ERR_DETACHED_HEAD
echo [ERROR] Detached HEAD state detected.
echo Please checkout a valid branch before running this script.
goto :SCRIPT_FAIL

:ERR_STAGE_FAIL
echo [ERROR] Failed to stage files with git add.
goto :SCRIPT_FAIL

:ERR_USER_CONFIG
echo [ERROR] Git user.name or user.email is not configured.
echo Please configure them first and run this script again:
echo   git config --local user.name "Your Name"
echo   git config --local user.email "you@example.com"
goto :SCRIPT_FAIL

:ERR_COMMIT_FAIL
echo [ERROR] Git commit failed.
goto :SCRIPT_FAIL

:SCRIPT_FAIL
echo.
echo Execution terminated with errors.

:FINISH
echo.
pause
endlocal