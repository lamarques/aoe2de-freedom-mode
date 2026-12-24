@echo off
call "%~dp0poc\population\install.cmd" install %*
exit /b %ERRORLEVEL%
