@echo off
setlocal EnableExtensions EnableDelayedExpansion
title Local Git Repository Initialization Tool
chcp 65001 >nul 2>&1

:: 1. Resolve Default Project Root (Two levels up from .git-command\git-initial\)
for %%I in ("%~dp0..\..") do (
    set "DEFAULT_ROOT=%%~fI"
    set "DEFAULT_PROJ=%%~nxI"
)
if "!DEFAULT_PROJ!"=="" set "DEFAULT_PROJ=!DEFAULT_ROOT!"

echo ======================================================
echo       Local Git Repository Initialization Tool
echo ======================================================
echo.

:: 2. Verify Git Installation
where git >nul 2>&1
if errorlevel 1 goto :ERR_NO_GIT

:: 3. Workspace Configuration
echo [1/5] Workspace Configuration
echo Detected Project Root : !DEFAULT_ROOT!
echo Detected Project Name : !DEFAULT_PROJ!
echo.

set "PROJECT_ROOT="
set /p "PROJECT_ROOT=Enter project root path [Press ENTER for default]: "
if defined PROJECT_ROOT set "PROJECT_ROOT=!PROJECT_ROOT:"=!"
if not defined PROJECT_ROOT set "PROJECT_ROOT=!DEFAULT_ROOT!"

:: Normalize Full Path and Strip Trailing Backslash (except drive root like C:\)
for %%I in ("!PROJECT_ROOT!") do set "PROJECT_ROOT=%%~fI"
if "!PROJECT_ROOT:~-1!"=="\" (
    if not "!PROJECT_ROOT:~-2!"==":\" set "PROJECT_ROOT=!PROJECT_ROOT:~0,-1!"
)

:: Create directory if it does not exist
if not exist "!PROJECT_ROOT!" (
    echo.
    echo [INFO] Directory does not exist: !PROJECT_ROOT!
    set "CREATE_DIR=Y"
    set /p "CREATE_DIR=Create this directory? [Y/N] [Default: Y]: "
    if /i not "!CREATE_DIR!"=="Y" goto :SCRIPT_CANCEL
    cmd /c "exit /b 0"
    mkdir "!PROJECT_ROOT!" 2>nul
    if errorlevel 1 goto :ERR_CREATE_DIR
    if not exist "!PROJECT_ROOT!" goto :ERR_CREATE_DIR
)

cd /d "!PROJECT_ROOT!" 2>nul
if errorlevel 1 goto :ERR_ACCESS_DIR

:: Build Safe Metadata File Paths
set "GIT_DIR_PATH=!PROJECT_ROOT!\.git"
set "IGNORE_FILE=!PROJECT_ROOT!\.gitignore"
if "!PROJECT_ROOT:~-1!"=="\" (
    set "GIT_DIR_PATH=!PROJECT_ROOT!.git"
    set "IGNORE_FILE=!PROJECT_ROOT!.gitignore"
)

:: Check if .git already exists at target root
if exist "!GIT_DIR_PATH!" (
    echo.
    echo [WARNING] A .git folder already exists at: !GIT_DIR_PATH!
    set "REINIT=N"
    set /p "REINIT=Re-initialize this existing repository? [Y/N] [Default: N]: "
    if /i not "!REINIT!"=="Y" goto :SCRIPT_CANCEL
) else (
    :: Check if target root is inside a parent Git repository
    set "PARENT_REPO="
    for /f "delims=" %%R in ('git rev-parse --show-toplevel 2^>nul') do set "PARENT_REPO=%%R"
    if defined PARENT_REPO (
        echo.
        echo [WARNING] This folder is inside an existing Git repository:
        echo           !PARENT_REPO!
        set "NESTED_OK=N"
        set /p "NESTED_OK=Create a nested repository here anyway? [Y/N] [Default: N]: "
        if /i not "!NESTED_OK!"=="Y" goto :SCRIPT_CANCEL
    )
)

echo.
echo Target Project Root : !PROJECT_ROOT!
echo Target .git Folder  : !GIT_DIR_PATH!
echo ======================================================
echo.

:: 4. Initialize Git Repository and Default Branch
echo [2/5] Initialize Repository and Default Branch
set "INIT_BRANCH="
set /p "INIT_BRANCH=Enter initial branch name [Press ENTER for 'main']: "
if defined INIT_BRANCH set "INIT_BRANCH=!INIT_BRANCH:"=!"
if not defined INIT_BRANCH set "INIT_BRANCH=main"

git check-ref-format "refs/heads/!INIT_BRANCH!" >nul 2>&1
if errorlevel 1 goto :ERR_BRANCH_NAME

git init -b "!INIT_BRANCH!"
if errorlevel 1 (
    echo [INFO] Falling back to legacy git init...
    git init
    if errorlevel 1 goto :ERR_INIT_FAIL
    git symbolic-ref HEAD "refs/heads/!INIT_BRANCH!"
    if errorlevel 1 goto :ERR_BRANCH_FAIL
)

git config core.quotepath false
echo [OK] Local Git repository initialized at: !GIT_DIR_PATH!
echo.

:: 5. Git User Identity
echo [3/5] Git User Identity
set "GIT_USER_NAME="
set "GIT_USER_EMAIL="
for /f "delims=" %%N in ('git config --get user.name 2^>nul') do set "GIT_USER_NAME=%%N"
for /f "delims=" %%E in ('git config --get user.email 2^>nul') do set "GIT_USER_EMAIL=%%E"

if defined GIT_USER_NAME (
    echo Current user.name  : !GIT_USER_NAME!
) else (
    echo Current user.name  : ^(not set^)
)
if defined GIT_USER_EMAIL (
    echo Current user.email : !GIT_USER_EMAIL!
) else (
    echo Current user.email : ^(not set^)
)

set "NEW_NAME="
set /p "NEW_NAME=Enter local user.name [Press ENTER to keep/skip]: "
if defined NEW_NAME set "NEW_NAME=!NEW_NAME:"=!"
if defined NEW_NAME (
    git config --local user.name "!NEW_NAME!"
    if errorlevel 1 goto :ERR_CONFIG_FAIL
    set "GIT_USER_NAME=!NEW_NAME!"
)

set "NEW_EMAIL="
set /p "NEW_EMAIL=Enter local user.email [Press ENTER to keep/skip]: "
if defined NEW_EMAIL set "NEW_EMAIL=!NEW_EMAIL:"=!"
if defined NEW_EMAIL (
    git config --local user.email "!NEW_EMAIL!"
    if errorlevel 1 goto :ERR_CONFIG_FAIL
    set "GIT_USER_EMAIL=!NEW_EMAIL!"
)

if not defined GIT_USER_NAME echo [WARNING] user.name is not set. Needed before committing.
if not defined GIT_USER_EMAIL echo [WARNING] user.email is not set. Needed before committing.
echo.

:: 6. Optional .gitignore Setup
echo [4/5] .gitignore Setup
if exist "!IGNORE_FILE!" (
    echo [INFO] Existing .gitignore detected. Keeping it unchanged.
    goto :STEP_COMMIT
)

set "CREATE_GITIGNORE=Y"
set /p "CREATE_GITIGNORE=Create a basic .gitignore file? [Y/N] [Default: Y]: "
if /i not "!CREATE_GITIGNORE!"=="Y" goto :STEP_COMMIT

set "IGNORE_CMD_DIR=N"
set /p "IGNORE_CMD_DIR=Exclude '.git-command/' folder in .gitignore? [Y/N] [Default: N]: "

:: Reset ERRORLEVEL left by empty `set /p` input before echo redirection
cmd /c "exit /b 0"
(
    echo # OS generated files
    echo .DS_Store
    echo Thumbs.db
    echo Desktop.ini
    echo.
    echo # Temporary and log files
    echo *.tmp
    echo *.bak
    echo *.swp
    echo *.log
) > "!IGNORE_FILE!"
if errorlevel 1 goto :ERR_GITIGNORE_FAIL
if not exist "!IGNORE_FILE!" goto :ERR_GITIGNORE_FAIL

if /i "!IGNORE_CMD_DIR!"=="Y" (
    cmd /c "exit /b 0"
    (
        echo.
        echo # Local git helper scripts
        echo .git-command/
    ) >> "!IGNORE_FILE!"
    if errorlevel 1 goto :ERR_GITIGNORE_FAIL
)
echo [OK] Created .gitignore at: !IGNORE_FILE!

:STEP_COMMIT
echo.
:: 7. Initial Commit (Optional)
echo [5/5] Initial Commit
set "COMMIT_STATUS=Skipped"

set "DO_COMMIT=Y"
set /p "DO_COMMIT=Stage all files and create initial commit? [Y/N] [Default: Y]: "
if /i not "!DO_COMMIT!"=="Y" goto :SHOW_SUMMARY

if not defined GIT_USER_NAME goto :ERR_USER_CONFIG
if not defined GIT_USER_EMAIL goto :ERR_USER_CONFIG

git add -A :/
if errorlevel 1 goto :ERR_STAGE_FAIL

set "HAS_CHANGES=0"
for /f "delims=" %%S in ('git status --porcelain 2^>nul') do set "HAS_CHANGES=1"

if "!HAS_CHANGES!"=="0" (
    set "COMMIT_STATUS=No new changes ^(working tree clean^)"
    echo [INFO] Working tree is clean. Nothing new to commit.
    goto :SHOW_SUMMARY
)

echo ------------------ STAGED FILES ------------------
git status --short
echo --------------------------------------------------

set "COMMIT_MSG="
set /p "COMMIT_MSG=Enter initial commit message [Press ENTER for 'Initial commit']: "
if defined COMMIT_MSG set "COMMIT_MSG=!COMMIT_MSG:"=!"
if not defined COMMIT_MSG set "COMMIT_MSG=Initial commit"

git commit -m "!COMMIT_MSG!"
if errorlevel 1 goto :ERR_COMMIT_FAIL
set "COMMIT_STATUS=Created"
echo [OK] Initial commit created successfully.

:SHOW_SUMMARY
set "ACTIVE_BRANCH=!INIT_BRANCH!"
for /f "delims=" %%B in ('git branch --show-current 2^>nul') do set "ACTIVE_BRANCH=%%B"

echo.
echo ======================================================
echo [SUCCESS] Local Git repository is ready.
echo   Project Root   : !PROJECT_ROOT!
echo   Git Directory  : !GIT_DIR_PATH!
echo   Active Branch  : !ACTIVE_BRANCH!
echo   Initial Commit : !COMMIT_STATUS!
echo   Mode           : Local only ^(no remote synced^)
echo ======================================================
goto :FINISH

:: --- Error Handlers ---

:ERR_NO_GIT
echo [ERROR] Git is not installed or not added to system PATH.
goto :SCRIPT_FAIL

:ERR_CREATE_DIR
echo [ERROR] Failed to create directory: !PROJECT_ROOT!
goto :SCRIPT_FAIL

:ERR_ACCESS_DIR
echo [ERROR] Failed to access directory: !PROJECT_ROOT!
goto :SCRIPT_FAIL

:ERR_BRANCH_NAME
echo [ERROR] Invalid branch name: !INIT_BRANCH!
goto :SCRIPT_FAIL

:ERR_INIT_FAIL
echo [ERROR] Failed to run git init in: !PROJECT_ROOT!
goto :SCRIPT_FAIL

:ERR_BRANCH_FAIL
echo [ERROR] Failed to set initial branch name: !INIT_BRANCH!
goto :SCRIPT_FAIL

:ERR_CONFIG_FAIL
echo [ERROR] Failed to write local Git configuration.
goto :SCRIPT_FAIL

:ERR_GITIGNORE_FAIL
echo [ERROR] Failed to create .gitignore file at: !IGNORE_FILE!
goto :SCRIPT_FAIL

:ERR_USER_CONFIG
echo [ERROR] Git user.name or user.email is missing.
echo Repository is initialized, but initial commit was stopped.
echo Run the commands below and commit manually:
echo   git config --local user.name "Your Name"
echo   git config --local user.email "you@example.com"
goto :SCRIPT_FAIL

:ERR_STAGE_FAIL
echo [ERROR] Failed to stage files with git add.
goto :SCRIPT_FAIL

:ERR_COMMIT_FAIL
echo [ERROR] Initial git commit failed.
goto :SCRIPT_FAIL

:SCRIPT_CANCEL
echo.
echo Initialization canceled by user.
goto :FINISH

:SCRIPT_FAIL
echo.
echo Execution terminated with errors.

:FINISH
echo.
pause
endlocal