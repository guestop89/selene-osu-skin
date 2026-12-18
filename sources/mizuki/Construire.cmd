@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
    python -X utf8 selene.py
) else (
    py -3 -X utf8 selene.py
)
if errorlevel 1 echo Verifiez que Python 3.9 ou plus recent est installe et que le fichier Mizuki est present.
pause
