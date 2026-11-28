@echo off
title Create Windows God Mode in Current Directory

set "TARGET_DIR=%~dp0GodMode.{ED7BA470-8E54-465E-825C-99712043E01C}"

if exist "%TARGET_DIR%" (
    echo God Mode folder already exists in this directory.
) else (
    md "%TARGET_DIR%"
    echo God Mode folder successfully created in the current directory!
)

pause