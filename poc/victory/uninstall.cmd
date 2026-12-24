@echo off
call "%~dp0install.cmd" uninstall %*
exit /b %ERRORLEVEL%
