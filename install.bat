@echo off
echo Installing required packages...
python -m pip install --upgrade pip
python -m pip install python-nmap anthropic

IF %ERRORLEVEL% NEQ 0 (
    echo Something went wrong during installation.
    pause
    exit /b %ERRORLEVEL%
)

echo Packages installed successfully.
pause
