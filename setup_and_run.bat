@echo off
echo Installing dependencies...
python -m pip install -r requirements.txt

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo Error: Failed to install dependencies.
    echo Make sure Python is installed and added to PATH.
    pause
    exit /b 1
)

echo.
echo Dependencies installed successfully!
echo.
echo Starting Flask application...
echo.
python app.py

pause

