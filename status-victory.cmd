@echo off
call "%~dp0poc\victory\install.cmd" status %*
exit /b %ERRORLEVEL%
