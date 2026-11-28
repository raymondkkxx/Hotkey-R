@echo off
setlocal enabledelayedexpansion

echo ======================================================
echo       Git Remote Branch ^& Sync to Latest Tool
echo ======================================================
echo.

:: 初始化反馈统计变量
set "STATUS_RESULT=FAILED"
set "FAIL_REASON=Unknown error"
set "OLD_COMMIT=N/A"
set "NEW_COMMIT=N/A"
set "LOCAL_BRANCH_NAME=N/A"
set "SELECTED_BRANCH=N/A"
set "CLEAN_SUMMARY=None"

:: 1. Configure repository path with defaults (Resolve two levels up)
for %%I in ("%~dp0..\..") do (
    set "DEFAULT_DIR=%%~fI"
    set "DEFAULT_PROJ=%%~nxI"
)

set "TARGET_DIR="
set /p "TARGET_DIR=Enter base directory path [Press ENTER for !DEFAULT_DIR!]: "
if not defined TARGET_DIR set "TARGET_DIR=!DEFAULT_DIR!"
set "TARGET_DIR=!TARGET_DIR:"=!"

set "TARGET_PROJ="
set /p "TARGET_PROJ=Enter project folder name [Press ENTER for !DEFAULT_PROJ!]: "
if not defined TARGET_PROJ set "TARGET_PROJ=!DEFAULT_PROJ!"
set "TARGET_PROJ=!TARGET_PROJ:"=!"

:: Smart path resolution: Prevent duplicate nesting if TARGET_DIR is already the project root
set "FULL_PATH=!TARGET_DIR!\!TARGET_PROJ!"
if not exist "!FULL_PATH!" (
    for %%P in ("!TARGET_DIR!") do set "CUR_FOLDER=%%~nxP"
    if /i "!CUR_FOLDER!"=="!TARGET_PROJ!" (
        set "FULL_PATH=!TARGET_DIR!"
    ) else if exist "!TARGET_DIR!\.git" (
        set "FULL_PATH=!TARGET_DIR!"
    )
)

echo.
echo Target project path: !FULL_PATH!
echo.

:: Validate directory and Git workspace
if not exist "!FULL_PATH!" (
    set "FAIL_REASON=Directory not found: !FULL_PATH!"
    echo [ERROR] !FAIL_REASON!
    goto REPORT
)

cd /d "!FULL_PATH!"
if errorlevel 1 (
    set "FAIL_REASON=Failed to access target directory: !FULL_PATH!"
    echo [ERROR] !FAIL_REASON!
    goto REPORT
)

git rev-parse --is-inside-work-tree >nul 2>&1
if errorlevel 1 (
    set "FAIL_REASON=The directory is not a valid Git repository."
    echo [ERROR] !FAIL_REASON!
    goto REPORT
)

:: 记录同步前的当前 HEAD 提交信息（只取短 hash + 日期，避免提交信息含 ! 或特殊符号导致批处理异常）
for /f "tokens=*" %%h in ('git log -1 --format^="%%h (%%cr)" 2^>nul') do set "OLD_COMMIT=%%h"

:: 2. Fetch latest changes from remote
echo ------------------------------------------------------
echo [1/3] Fetching remote branches and metadata...
echo ------------------------------------------------------
git fetch --all --prune --tags
if errorlevel 1 (
    echo [WARNING] Failed to fetch from remote. Check your network or credentials.
    echo Proceeding with local cache...
)
echo.

:: 获取当前所在的本地分支名称
set "CUR_LOCAL_BRANCH="
for /f "tokens=*" %%c in ('git branch --show-current 2^>nul') do set "CUR_LOCAL_BRANCH=%%c"

:: 3. List and select remote branch
echo ------------------------------------------------------
echo [2/3] Select a remote branch:
echo ------------------------------------------------------
set b_count=0
set "DEFAULT_IDX="
for /f "tokens=*" %%i in ('git branch -r --no-color 2^>nul ^| findstr /v /c:"origin/HEAD"') do (
    set "raw_b=%%i"
    set "raw_b=!raw_b: =!"
    if not "!raw_b!"=="" (
        set /a b_count+=1
        set "branch_!b_count!=!raw_b!"

        for /f "tokens=1* delims=/" %%a in ("!raw_b!") do set "check_local=%%b"
        if defined CUR_LOCAL_BRANCH (
            if /i "!check_local!"=="!CUR_LOCAL_BRANCH!" (
                set "DEFAULT_IDX=!b_count!"
                echo   [!b_count!] !raw_b!  ^<-- [Current]
            ) else (
                echo   [!b_count!] !raw_b!
            )
        ) else (
            echo   [!b_count!] !raw_b!
        )
    )
)

if %b_count% equ 0 (
    set "FAIL_REASON=No remote branches found in repository."
    echo [ERROR] !FAIL_REASON!
    goto REPORT
)

if not defined DEFAULT_IDX set "DEFAULT_IDX=1"
set "DEFAULT_BRANCH_NAME=!branch_%DEFAULT_IDX%!"

echo.
:CHOOSE_BRANCH
set "b_choice="
set /p "b_choice=Enter branch index [1-%b_count%, Press ENTER for !DEFAULT_IDX! (!DEFAULT_BRANCH_NAME!)]: "
if not defined b_choice set "b_choice=!DEFAULT_IDX!"

:: 防止输入非数字或带特殊字符导致变量名非法
set "VALID_CHOICE=0"
for /l %%n in (1,1,%b_count%) do (
    if "!b_choice!"=="%%n" set "VALID_CHOICE=1"
)
if "!VALID_CHOICE!"=="0" (
    echo [INFO] Invalid input. Please enter a number between 1 and %b_count%.
    goto CHOOSE_BRANCH
)

set "SELECTED_BRANCH=!branch_%b_choice%!"
echo.
echo Selected remote branch: !SELECTED_BRANCH!
echo.

:: 4. Extract local branch name and synchronize to latest
echo ------------------------------------------------------
echo [3/3] Switching and synchronizing to the latest version...
echo Warning: Untracked files and local uncommitted changes will be wiped.
echo ------------------------------------------------------

for /f "tokens=1* delims=/" %%a in ("!SELECTED_BRANCH!") do set "LOCAL_BRANCH_NAME=%%b"

git checkout -B !LOCAL_BRANCH_NAME! !SELECTED_BRANCH!
if errorlevel 1 (
    set "FAIL_REASON=Failed to checkout branch [!LOCAL_BRANCH_NAME!] from [!SELECTED_BRANCH!]."
    echo [ERROR] !FAIL_REASON!
    goto REPORT
)

git reset --hard !SELECTED_BRANCH!
if errorlevel 1 (
    set "FAIL_REASON=Failed to reset hard to [!SELECTED_BRANCH!]."
    echo [ERROR] !FAIL_REASON!
    goto REPORT
)

set "CLEAN_COUNT=0"
git clean -fd > "%temp%\git_clean_out.txt" 2>&1
if exist "%temp%\git_clean_out.txt" (
    for /f "tokens=*" %%f in (%temp%\git_clean_out.txt) do (
        echo   %%f
        set /a CLEAN_COUNT+=1
    )
    del /q "%temp%\git_clean_out.txt" >nul 2>&1
)
set "CLEAN_SUMMARY=!CLEAN_COUNT! untracked item(s) removed"

for /f "tokens=*" %%h in ('git log -1 --format^="%%h (%%cr) by %%an" 2^>nul') do set "NEW_COMMIT=%%h"
set "STATUS_RESULT=SUCCESS"

echo.
echo ======================================================
echo Latest Commit File Changes:
echo ======================================================
git log -1 --stat

:REPORT
echo.
echo ======================================================
echo                EXECUTION SUMMARY REPORT
echo ======================================================
echo   Status          : !STATUS_RESULT!
if /i "!STATUS_RESULT!"=="FAILED" (
    echo   Error Reason    : !FAIL_REASON!
)
echo   Project Path    : !FULL_PATH!
echo   Target Branch   : !LOCAL_BRANCH_NAME! ^<-- !SELECTED_BRANCH!
echo   Previous Commit : !OLD_COMMIT!
echo   Current Commit  : !NEW_COMMIT!
echo   Workspace Clean : !CLEAN_SUMMARY!
echo ======================================================

:KEEP_OPEN
echo.
echo Execution finished. Press ENTER or any key to close this window...
pause >nul
endlocal