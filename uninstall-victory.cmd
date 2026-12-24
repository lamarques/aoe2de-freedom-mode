@echo off
call "%~dp0poc\victory\install.cmd" uninstall %*
exit /b %ERRORLEVEL%
