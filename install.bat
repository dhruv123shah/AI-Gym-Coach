@echo off
setlocal EnableExtensions
title AI Gym Coach - Install
cd /d "%~dp0"
set "LOG=%~dp0install_log.txt"
echo === Install started %DATE% %TIME% === > "%LOG%"

echo.
echo ==========================================================
echo   AI Gym Coach - one-click installer
echo   The first run can take 5-10 minutes.
echo ==========================================================
echo.

set "PY=.venv\Scripts\python.exe"

REM ---------- 1. Python 3.11 (MediaPipe needs Python 3.9-3.12) ----------
echo [1/4] Checking for Python 3.11...
if exist "%PY%" (
    "%PY%" -c "import sys; sys.exit(0 if sys.version_info[:2]==(3,11) else 1)" >nul 2>&1
    if not errorlevel 1 goto have_venv
    echo       Existing environment uses the wrong Python version - rebuilding it...
    rmdir /s /q .venv
)

set "BASEPY="
py -3.11 --version >nul 2>&1 && set "BASEPY=py -3.11"
if defined BASEPY goto make_venv
if exist "%LOCALAPPDATA%\Programs\Python\Python311\python.exe" (
    set "BASEPY=%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
    goto make_venv
)

echo       Installing Python 3.11 with winget (your other Python versions are not touched)...
winget install --id Python.Python.3.11 -e --silent --accept-package-agreements --accept-source-agreements
if exist "%LOCALAPPDATA%\Programs\Python\Python311\python.exe" (
    set "BASEPY=%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
    goto make_venv
)
py -3.11 --version >nul 2>&1 && set "BASEPY=py -3.11"
if defined BASEPY goto make_venv
echo.
echo  ERROR: Could not install Python 3.11 automatically.
echo  Install Python 3.11 from https://www.python.org/downloads/ then run install.bat again.
echo  ERROR: Python 3.11 install failed >> "%LOG%"
pause
exit /b 1

:make_venv
echo       Creating virtual environment with Python 3.11...
%BASEPY% -m venv .venv
if not exist "%PY%" (
    echo  ERROR: Could not create the virtual environment.
    pause
    exit /b 1
)

:have_venv
echo [1/4] Python 3.11 environment ready.

REM ---------- 2. Packages ----------
echo [2/4] Installing packages (this is the slow part)...
"%PY%" -m pip install --upgrade pip >> "%LOG%" 2>&1
"%PY%" -m pip install -r "Main App\requirements.txt"
if errorlevel 1 (
    echo  ERROR: Package install failed. See the messages above.
    echo  ERROR: pip install failed >> "%LOG%"
    pause
    exit /b 1
)

REM ---------- 3. Settings file ----------
echo [3/4] Settings file...
set "NEW_ENV="
if not exist ".env" (
    copy ".env.example" ".env" >nul
    set "NEW_ENV=1"
)

REM ---------- 4. Check ----------
echo [4/4] Checking the setup...
"%PY%" scripts\check_setup.py >> "%LOG%" 2>&1
echo === Install finished %DATE% %TIME% === >> "%LOG%"

echo.
echo ==========================================================
echo   Check results:
echo ==========================================================
findstr /L /C:"[OK]" /C:"[FAIL]" /C:"[WARN]" /C:"RESULT" /C:"Python " "%LOG%"
echo.
echo Full log: install_log.txt
if defined NEW_ENV (
    echo.
    echo  A settings file ^(.env^) was created. Paste your Groq API key after
    echo  GROQ_API_KEY= and save it, then double-click run.bat. Opening it now...
    start "" notepad ".env"
) else (
    echo  All set. Double-click run.bat to start the app.
)
echo.
pause
