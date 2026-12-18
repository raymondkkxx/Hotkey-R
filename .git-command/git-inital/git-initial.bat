@echo off
setlocal EnableExtensions EnableDelayedExpansion
title Git Repository Initialization Tool
chcp 65001 >nul 2>&1

:: 1. Resolve Default Project Root
:: Supports both:
::   - (ProjectRoot)\.git-command\git-initial\  (two levels up)
::   - (ProjectRoot)\git-initial\               (one level up)
set "DEFAULT_ROOT="
set "DEFAULT_PROJ="
set "SCRIPT_REL_DIR=git-initial/"
set "PARENT_NAME="

for %%I in ("%~dp0..") do set "PARENT_NAME=%%~nxI"

if /i "!PARENT_NAME!"==".git-command" (
    for %%I in ("%~dp0..\..") do (
        set "DEFAULT_ROOT=%%~fI"
        set "DEFAULT_PROJ=%%~nxI"
    )
    set "SCRIPT_REL_DIR=.git-command/"
) else (
    for %%I in ("%~dp0..") do (
        set "DEFAULT_ROOT=%%~fI"
        set "DEFAULT_PROJ=%%~nxI"
    )
)
if "!DEFAULT_PROJ!"=="" set "DEFAULT_PROJ=!DEFAULT_ROOT!"

echo ======================================================
echo          Git Repository Initialization Tool
echo ======================================================
echo.

:: 2. Verify Git Installation
where git >nul 2>&1
if errorlevel 1 goto :ERR_NO_GIT

:: 3. Workspace Configuration
echo [1/7] Workspace Configuration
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
    mkdir "!PROJECT_ROOT!" 2>nul
    if errorlevel 1 goto :ERR_CREATE_DIR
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
echo [2/7] Initialize Repository and Default Branch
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
echo [OK] Git repository initialized at: !GIT_DIR_PATH!
echo.

:: 5. Git User Identity
echo [3/7] Git User Identity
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
echo [4/7] .gitignore Setup
if exist "!IGNORE_FILE!" (
    echo [INFO] Existing .gitignore detected. Keeping it unchanged.
    goto :STEP_REMOTE
)

set "CREATE_GITIGNORE=Y"
set /p "CREATE_GITIGNORE=Create a basic .gitignore file? [Y/N] [Default: Y]: "
if /i not "!CREATE_GITIGNORE!"=="Y" goto :STEP_REMOTE

set "IGNORE_CMD_DIR=N"
set /p "IGNORE_CMD_DIR=Exclude '!SCRIPT_REL_DIR!' folder in .gitignore? [Y/N] [Default: N]: "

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

if /i "!IGNORE_CMD_DIR!"=="Y" (
    (
        echo.
        echo # Local git helper scripts
        echo !SCRIPT_REL_DIR!
    ) >> "!IGNORE_FILE!"
)
echo [OK] Created .gitignore at: !IGNORE_FILE!

:STEP_REMOTE
echo.
:: 7. Remote Origin Configuration (Optional)
echo [5/7] Remote Origin Configuration
set "CURRENT_ORIGIN="
for /f "delims=" %%U in ('git remote get-url origin 2^>nul') do set "CURRENT_ORIGIN=%%U"

if defined CURRENT_ORIGIN (
    echo Current origin URL : !CURRENT_ORIGIN!
    set "REMOTE_URL="
    set /p "REMOTE_URL=Enter new origin URL to replace [Press ENTER to keep]: "
) else (
    set "REMOTE_URL="
    set /p "REMOTE_URL=Enter remote 'origin' URL [Press ENTER to skip]: "
)
if defined REMOTE_URL set "REMOTE_URL=!REMOTE_URL:"=!"

if not defined REMOTE_URL goto :STEP_COMMIT

if defined CURRENT_ORIGIN (
    git remote set-url origin "!REMOTE_URL!"
    if errorlevel 1 goto :ERR_REMOTE_FAIL
    echo [OK] Updated remote 'origin' to: !REMOTE_URL!
) else (
    git remote add origin "!REMOTE_URL!"
    if errorlevel 1 goto :ERR_REMOTE_FAIL
    echo [OK] Added remote 'origin': !REMOTE_URL!
)

:STEP_COMMIT
echo.
:: 8. Initial Commit (Optional)
echo [6/7] Initial Commit
set "DO_COMMIT=Y"
set /p "DO_COMMIT=Stage all files and create initial commit? [Y/N] [Default: Y]: "
if /i not "!DO_COMMIT!"=="Y" goto :STEP_PUSH

if not defined GIT_USER_NAME goto :ERR_USER_CONFIG
if not defined GIT_USER_EMAIL goto :ERR_USER_CONFIG

git add -A :/
if errorlevel 1 goto :ERR_STAGE_FAIL

set "HAS_CHANGES=0"
for /f "delims=" %%S in ('git status --porcelain 2^>nul') do set "HAS_CHANGES=1"

if "!HAS_CHANGES!"=="0" (
    echo [INFO] Working tree is empty. Nothing to commit yet.
    goto :STEP_PUSH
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
echo [OK] Initial commit created successfully.

:STEP_PUSH
echo.
:: 9. Optional Initial Push
echo [7/7] Initial Push
set "FINAL_ORIGIN="
for /f "delims=" %%U in ('git remote get-url origin 2^>nul') do set "FINAL_ORIGIN=%%U"

set "ACTIVE_BRANCH=!INIT_BRANCH!"
for /f "delims=" %%B in ('git branch --show-current 2^>nul') do set "ACTIVE_BRANCH=%%B"

if not defined FINAL_ORIGIN (
    echo [INFO] No remote 'origin' configured. Skipping push.
    goto :SHOW_SUMMARY
)

git rev-parse --verify HEAD >nul 2>&1
if errorlevel 1 (
    echo [INFO] No commits exist yet. Skipping initial push.
    goto :SHOW_SUMMARY
)

set "DO_PUSH=N"
set /p "DO_PUSH=Push '!ACTIVE_BRANCH!' to origin/!ACTIVE_BRANCH! now? [Y/N] [Default: N]: "
if /i not "!DO_PUSH!"=="Y" (
    echo [INFO] Skipped push. You can sync later using your push tool.
    goto :SHOW_SUMMARY
)

git push -u origin "!ACTIVE_BRANCH!"
if errorlevel 1 goto :ERR_PUSH_FAIL
echo [OK] Pushed !ACTIVE_BRANCH! to origin/!ACTIVE_BRANCH!.

:SHOW_SUMMARY
echo.
echo ======================================================
echo [SUCCESS] Git repository setup complete!
echo   Project Root   : !PROJECT_ROOT!
echo   Git Directory  : !GIT_DIR_PATH!
echo   Active Branch  : !ACTIVE_BRANCH!
if defined FINAL_ORIGIN (
    echo   Remote Origin  : !FINAL_ORIGIN!
) else (
    echo   Remote Origin  : ^(not configured^)
)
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

:ERR_REMOTE_FAIL
echo [ERROR] Failed to configure remote 'origin': !REMOTE_URL!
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
echo [ERROR] Initial git commit failed!
goto :SCRIPT_FAIL

:ERR_PUSH_FAIL
echo.
echo ======================================================
echo [FAILED] Initial push failed! Troubleshooting checklist:
echo 1. Verify the remote URL and network connection.
echo 2. Check your GitHub authentication credentials.
echo 3. Confirm the remote repository is empty or has no conflicts.
echo ======================================================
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