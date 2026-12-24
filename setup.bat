@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Python Launcher was not found.
  echo Install Python 3.11 or 3.12 from https://www.python.org/downloads/
  echo Enable the Python Launcher during installation.
  pause
  exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
  echo Creating the project virtual environment...
  py -3.11 -m venv .venv
  if errorlevel 1 py -3.12 -m venv .venv
  if errorlevel 1 (
    echo Could not create a Python 3.11 or 3.12 environment.
    echo Check that one of those versions is installed: py -0p
    pause
    exit /b 1
  )
)
echo Updating pip...
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto failed
echo Installing Hadamard Harbor dependencies...
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto failed
echo.
echo Setup completed. Run start.bat to launch Hadamard Harbor.
pause
exit /b 0
:failed
echo Setup failed. Check your internet connection and the error shown above.
pause
exit /b 1
