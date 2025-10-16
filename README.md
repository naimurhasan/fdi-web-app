# FDI Predictor Web Application 🌍

A web-based Foreign Direct Investment (FDI) classification tool powered by deep learning. This application predicts whether a country will attract High or Low FDI based on 15 business obstacle indicators.

## 🎯 Features

- **High Accuracy**: 91.7% prediction accuracy using ensemble deep learning models
- **Interactive Interface**: User-friendly web interface with real-time predictions
- **Country Presets**: Pre-loaded data for 60 countries
- **Smart Recommendations**: Actionable insights based on predictions
- **Visual Analytics**: Confidence scores, obstacle rankings, and risk assessment
- **Cloud-Ready**: Designed for easy deployment to cloud platforms

![screenshot](screenshot.png)

## 📊 Model Information

- **Ensemble Models**: 3 neural network architectures (Ultra-Wide, Multi-Branch, Deep Residual)
- **Accuracy**: 91.7%
- **Features**: 48 engineered features from 15 core business obstacles
- **Dataset**: 60 countries with business environment data

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Virtual environment (recommended)

### Installation

1. **Navigate to the project directory:**
   ```bash
   cd fdi-web-app
   ```

2. **Create and activate virtual environment:**
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate on macOS/Linux
   source venv/bin/activate
   
   # Activate on Windows
   venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python main.py
   ```

5. **Open your browser:**
   Navigate to `http://localhost:8000`

## 📖 Usage

### Using the Web Interface

1. **Select a Country** (Optional): Choose from the dropdown to load pre-filled data
2. **Adjust Indicators**: Use sliders to set business obstacle values (0-100)
   - 0 = No obstacle
   - 100 = Severe obstacle
3. **Predict**: Click "Predict FDI Potential" to get results
4. **Review Results**: See classification, confidence score, and recommendations

### Business Obstacle Indicators

The model evaluates 15 key business environment factors:

- 💰 Access to Finance
- 🏞️ Access to Land
- 📄 Business Licenses & Permits
- 🚫 Corruption
- ⚖️ Courts
- 🚨 Crime, Theft and Disorder
- 🛃 Customs & Trade Regulations
- ⚡ Electricity
- 🎓 Inadequately Educated Workforce
- 👷 Labor Regulations
- 🏛️ Political Instability
- 📊 Practices of Informal Sector
- 📝 Tax Administration
- 💼 Tax Rates
- 🚚 Transportation

## 🔧 API Endpoints

### GET /
Returns the main web interface

### GET /api/countries
Returns list of available countries
```json
{
  "countries": ["Albania", "Cyprus", "Germany", ...]
}
```

### GET /api/country/{country_name}
Returns feature data for a specific country
```json
{
  "country": "Albania",
  "features": {
    "Access to finance": 3.1,
    "Corruption": 8.4,
    ...
  }
}
```

### POST /api/predict
Make FDI prediction

**Request Body:**
```json
{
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
}
```

**Response:**
```json
{
  "classification": "High FDI",
  "confidence": 95.7,
  "probability": 0.957,
  "prediction": 1,
  "recommendations": ["...", "..."],
  "top_obstacles": [
    {"name": "Tax rates", "value": 35.0},
    {"name": "Inadequately educated workforce", "value": 30.0},
    ...
  ],
  "risk_level": "Moderate Risk"
}
```

### GET /api/model-info
Returns model metadata
```json
{
  "accuracy": "91.7",
  "num_models": 3,
  "num_features": 48,
  "model_names": [...]
}
```

### GET /health
Health check endpoint for monitoring
```json
{
  "status": "healthy",
  "service": "FDI Predictor API"
}
```

## 🌐 Cloud Deployment

### Deploy to Heroku

1. **Create a Procfile:**
   ```
   web: uvicorn main:app --host 0.0.0.0 --port $PORT
   ```

2. **Create runtime.txt:**
   ```
   python-3.11.0
   ```

3. **Deploy:**
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

### Deploy to Google Cloud Run

1. **Create Dockerfile:**
   ```dockerfile
   FROM python:3.11-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt
   COPY . .
   CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
   ```

2. **Deploy:**
   ```bash
   gcloud run deploy fdi-predictor --source .
   ```

### Deploy to AWS Elastic Beanstalk

1. **Initialize EB:**
   ```bash
   eb init -p python-3.11 fdi-predictor
   eb create fdi-predictor-env
   eb deploy
   ```

## 📁 Project Structure

```
fdi-web-app/
├── main.py                    # FastAPI application
├── fdi_predictor.py          # Prediction module
├── requirements.txt          # Python dependencies
├── symmetry-supplementary.csv # Country data
├── models/                   # Pre-trained models
│   ├── fdi_model_1_ultra_wide.keras
│   ├── fdi_model_2_multi_branch.keras
│   ├── fdi_model_3_deep_residual.keras
│   ├── fdi_scaler.pkl
│   ├── fdi_feature_names.json
│   └── fdi_model_metadata.json
├── static/                   # Frontend assets
│   └── app.js
└── templates/                # HTML templates
    └── index.html
```

## 🔍 Understanding the Predictions

### What is FDI?

**Foreign Direct Investment (FDI)** is investment from foreign companies or individuals into a country's businesses and economy.

### Classifications

- **High FDI**: Country is attractive to foreign investors despite business obstacles
- **Low FDI**: Business environment may discourage foreign investment

### Confidence Score

- Represents the model's certainty in its prediction (0-100%)
- Higher confidence means more certain prediction

### Risk Levels

- **Low Risk**: Average obstacles < 10
- **Moderate Risk**: Average obstacles 10-20
- **High Risk**: Average obstacles 20-30
- **Very High Risk**: Average obstacles > 30

## 🛠️ Development

### Running in Development Mode

```bash
# With auto-reload
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest
```

### Environment Variables

Create a `.env` file for configuration:
```
DEBUG=True
MODEL_DIR=models
DATA_FILE=symmetry-supplementary.csv
```

## 📝 License

MIT License - Feel free to use this project for your own purposes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Support

For issues or questions, please open an issue in the repository.

## 🙏 Acknowledgments

- Built with FastAPI and TensorFlow
- Model trained on business environment data from 60 countries
- Achieved 91.7% accuracy using ensemble deep learning

## 👥 Contributors

- **Md Naimur Hasan**
- **Md Kamrul Hasan**

---

**Made with ❤️ for better investment decisions**
