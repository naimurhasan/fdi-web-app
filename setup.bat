@echo off
REM FDI Predictor Web App - Setup Script for Windows

echo 🚀 Setting up FDI Predictor Web Application...
echo ================================================

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python 3 is not installed. Please install Python 3.8 or higher.
    exit /b 1
)

echo ✅ Python found
python --version

REM Create virtual environment
echo.
echo 📦 Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo.
echo ⬆️  Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo.
echo 📥 Installing dependencies...
pip install -r requirements.txt

echo.
echo ✅ Setup complete!
echo.
echo 🎯 To start the application:
echo    1. Activate the virtual environment:
echo       venv\Scripts\activate.bat
echo    2. Run the application:
echo       python main.py
echo    3. Open your browser to:
echo       http://localhost:8000
echo.
echo 💡 To deactivate the virtual environment later, run: deactivate

pause
