@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Project environment not found. Run setup.bat first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -m pytest -q
set TEST_EXIT=%ERRORLEVEL%
if not "%TEST_EXIT%"=="0" echo One or more tests failed.
pause
exit /b %TEST_EXIT%
