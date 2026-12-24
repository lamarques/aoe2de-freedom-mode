@echo off
call "%~dp0poc\victory\install.cmd" install %*
exit /b %ERRORLEVEL%
