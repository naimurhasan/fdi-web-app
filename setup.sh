#!/bin/bash

# FDI Predictor Web App - Setup Script for macOS/Linux

echo "🚀 Setting up FDI Predictor Web Application..."
echo "================================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"

# Create virtual environment
echo ""
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo ""
echo "📥 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "🎯 To start the application:"
echo "   1. Activate the virtual environment:"
echo "      source venv/bin/activate"
echo "   2. Run the application:"
echo "      python main.py"
echo "   3. Open your browser to:"
echo "      http://localhost:8000"
echo ""
echo "💡 To deactivate the virtual environment later, run: deactivate"
