@echo off
call "%~dp0poc\population\install.cmd" status %*
exit /b %ERRORLEVEL%
