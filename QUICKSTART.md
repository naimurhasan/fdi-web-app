# 🚀 Quick Start Guide

## Fastest Way to Run the FDI Predictor Web App

### Option 1: Automated Setup (Recommended)

**On macOS/Linux:**
```bash
cd fdi-web-app
./setup.sh
source venv/bin/activate
python main.py
```

**On Windows:**
```cmd
cd fdi-web-app
setup.bat
venv\Scripts\activate.bat
python main.py
```

### Option 2: Manual Setup

```bash
# Navigate to the directory
cd fdi-web-app

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate.bat  # Windows

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

### Access the Application

Open your browser and go to: **http://localhost:8000**

## 📱 Using the Application

### Quick Test with Pre-loaded Country

1. Open http://localhost:8000
2. Select "Albania" from the country dropdown
3. Click "🔮 Predict FDI Potential"
4. View the results!

### Custom Prediction

1. Leave country dropdown empty (or select a country and modify values)
2. Adjust the sliders for each business obstacle
3. Click "🔮 Predict FDI Potential"
4. Review:
   - Classification (High FDI or Low FDI)
   - Confidence score
   - Top obstacles
   - Actionable recommendations

## 🎯 Understanding Your Results

### Classification
- **High FDI**: Country environment is favorable for foreign investment
- **Low FDI**: Business obstacles may discourage investment

### Confidence Score
- Shows how certain the model is about its prediction
- Higher percentage = more confident

### Risk Level
- **Low Risk**: Average obstacles < 10
- **Moderate Risk**: Average obstacles 10-20
- **High Risk**: Average obstacles 20-30
- **Very High Risk**: Average obstacles > 30

### Recommendations
- Actionable insights based on your inputs
- Highlights which obstacles to focus on reducing

## 🛑 Troubleshooting

### Port Already in Use
If port 8000 is busy, you can use a different port:
```bash
uvicorn main:app --host 0.0.0.0 --port 8080
```
Then access at http://localhost:8080

### Dependencies Installation Fails
Try upgrading pip first:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Models Not Loading
Ensure you're in the `fdi-web-app` directory and the `models/` folder contains all files.

## 🌐 API Usage

You can also use the API directly:

```bash
curl -X POST "http://localhost:8000/api/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "access_to_finance": 25.0,
    "access_to_land": 10.0,
    "business_licenses": 15.0,
    "corruption": 20.0,
    "courts": 12.0,
    "crime": 8.0,
    "customs": 10.0,
    "electricity": 18.0,
    "educated_workforce": 30.0,
    "labor_regulations": 15.0,
    "political_instability": 22.0,
    "informal_sector": 25.0,
    "tax_administration": 14.0,
    "tax_rates": 35.0,
    "transportation": 20.0
  }'
```

## 📊 Sample Countries to Try

- **Albania** - High FDI example
- **Cyprus** - High FDI example
- **Germany** - Low FDI example
- **Turkey** - Low FDI example

## ⏹️ Stopping the Application

Press `Ctrl + C` in the terminal where the app is running.

To deactivate the virtual environment:
```bash
deactivate
```

---

**Need more help?** Check the full README.md file for detailed documentation.
