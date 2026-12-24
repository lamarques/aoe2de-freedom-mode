@echo off
setlocal EnableDelayedExpansion
cd /d "%~dp0"
where py >nul 2>&1
if not errorlevel 1 (
    py -3 install.py %*
    set "EXITCODE=!ERRORLEVEL!"
) else (
    where python >nul 2>&1
    if errorlevel 1 (
        echo Python 3.9 or newer is required. Install Python and try again.
        pause
        exit /b 1
    )
    python install.py %*
    set "EXITCODE=!ERRORLEVEL!"
)
echo.
pause
exit /b !EXITCODE!
