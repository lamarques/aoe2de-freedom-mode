@echo off
call "%~dp0poc\population\install.cmd" uninstall %*
exit /b %ERRORLEVEL%
