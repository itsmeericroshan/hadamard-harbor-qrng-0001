@echo off
setlocal EnableExtensions EnableDelayedExpansion
cd /d "%~dp0"
where git >nul 2>nul
if errorlevel 1 (
  echo Git was not found. Install Git for Windows from https://git-scm.com/download/win
  pause
  exit /b 1
)
if not exist ".git" git init
if errorlevel 1 goto failed
git add -A
if errorlevel 1 goto failed
git diff --cached --quiet
if errorlevel 1 (
  git commit -m "Initial release: Hadamard Harbor QRNG"
  if errorlevel 1 (
    echo If Git reports an unknown identity, configure user.name and user.email, then rerun.
    goto failed
  )
) else (
  git rev-parse --verify HEAD >nul 2>nul
  if errorlevel 1 (
    echo No commit exists yet, but no files are staged. Check the project folder.
    goto failed
  )
)
git branch -M main
if errorlevel 1 goto failed
git remote get-url origin >nul 2>nul
if errorlevel 1 (
  set /p REMOTE_URL=Paste the HTTPS URL of your empty GitHub repository: 
  if not defined REMOTE_URL goto failed
  git remote add origin "!REMOTE_URL!"
) else (
  echo Existing origin remote:
  git remote -v
  set /p CHANGE_REMOTE=Change the origin remote? Enter Y or N: 
  if /I "!CHANGE_REMOTE!"=="Y" (
    set /p REMOTE_URL=Paste the new GitHub HTTPS repository URL: 
    if not defined REMOTE_URL goto failed
    git remote set-url origin "!REMOTE_URL!"
  )
)
if errorlevel 1 goto failed
git push -u origin main
if errorlevel 1 goto failed
echo.
echo Hadamard Harbor was pushed to GitHub successfully.
pause
exit /b 0
:failed
echo Publishing did not complete. Review the Git output above; your local project files remain available.
pause
exit /b 1
