#!/usr/bin/env python3
"""
FastAPI Web Application for FDI Prediction

This application provides a web interface for predicting Foreign Direct Investment
classification based on business obstacle indicators.
"""

from fastapi import FastAPI, Request, HTTPException, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field, ConfigDict
from typing import Dict, List, Optional, Any
import uvicorn
import os

from fdi_predictor import FDIPredictor

# Initialize FastAPI app
app = FastAPI(
    title="FDI Predictor API",
    description="Foreign Direct Investment Classification using Deep Learning",
    version="1.0.0"
)

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Initialize predictor (lazy loading)
predictor = None


def get_predictor():
    """Lazy load the predictor to avoid loading models on import."""
    global predictor
    if predictor is None:
        predictor = FDIPredictor()
    return predictor


class PredictionRequest(BaseModel):
    """Request model for FDI prediction."""
    access_to_finance: float = Field(..., ge=0, le=100, description="Access to finance (0-100)")
    access_to_land: float = Field(..., ge=0, le=100, description="Access to land (0-100)")
    business_licenses: float = Field(..., ge=0, le=100, description="Business licenses and permits (0-100)")
    corruption: float = Field(..., ge=0, le=100, description="Corruption (0-100)")
    courts: float = Field(..., ge=0, le=100, description="Courts (0-100)")
    crime: float = Field(..., ge=0, le=100, description="Crime, theft and disorder (0-100)")
    customs: float = Field(..., ge=0, le=100, description="Customs and trade regulations (0-100)")
    electricity: float = Field(..., ge=0, le=100, description="Electricity (0-100)")
    educated_workforce: float = Field(..., ge=0, le=100, description="Inadequately educated workforce (0-100)")
    labor_regulations: float = Field(..., ge=0, le=100, description="Labor regulations (0-100)")
    political_instability: float = Field(..., ge=0, le=100, description="Political instability (0-100)")
    informal_sector: float = Field(..., ge=0, le=100, description="Practices of the informal sector (0-100)")
    tax_administration: float = Field(..., ge=0, le=100, description="Tax administration (0-100)")
    tax_rates: float = Field(..., ge=0, le=100, description="Tax rates (0-100)")
    transportation: float = Field(..., ge=0, le=100, description="Transportation (0-100)")
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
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
        }
    )


class ObstacleItem(BaseModel):
    """Model for obstacle item."""
    name: str
    value: float


class PredictionResponse(BaseModel):
    """Response model for FDI prediction."""
    classification: str
    confidence: float
    probability: float
    prediction: int
    recommendations: List[str]
    top_obstacles: List[ObstacleItem]
    risk_level: str


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Render the home page."""
    pred = get_predictor()
    
    # Load countries for dropdown
    countries = pred.load_countries_from_csv()
    country_names = [c['country'] for c in countries]
    
    # Get model info
    model_info = pred.get_model_info()
    
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "countries": country_names,
            "model_accuracy": model_info['accuracy'],
            "num_models": model_info['num_models']
        }
    )


@app.get("/api/countries")
async def get_countries():
    """Get list of available countries."""
    pred = get_predictor()
    countries = pred.load_countries_from_csv()
    return {"countries": [c['country'] for c in countries]}


@app.get("/api/country/{country_name}")
async def get_country_data(country_name: str):
    """Get feature data for a specific country."""
    pred = get_predictor()
    countries = pred.load_countries_from_csv()
    
    for country in countries:
        if country['country'] == country_name:
            return {"country": country_name, "features": country['features']}
    
    raise HTTPException(status_code=404, detail="Country not found")


@app.post("/api/predict", response_model=PredictionResponse)
async def predict(data: PredictionRequest):
    """Make FDI prediction based on business obstacles."""
    pred = get_predictor()
    
    # Convert request to feature dictionary
    features = {
        'Access to finance': data.access_to_finance,
        'Access to land': data.access_to_land,
        'Business licenses and permits': data.business_licenses,
        'Corruption': data.corruption,
        'Courts': data.courts,
        'Crime, theft and disorder': data.crime,
        'Customs and trade regulations': data.customs,
        'Electricity': data.electricity,
        'Inadequately educated workforce': data.educated_workforce,
        'Labor regulations': data.labor_regulations,
        'Political instability': data.political_instability,
        'Practices of the informal sector': data.informal_sector,
        'Tax administration': data.tax_administration,
        'Tax rates': data.tax_rates,
        'Transportation': data.transportation
    }
    
    # Make prediction
    result = pred.predict(features)
    
    # Analyze obstacles and provide recommendations
    recommendations = generate_recommendations(features, result)
    top_obstacles = get_top_obstacles(features)
    risk_level = assess_risk_level(features)
    
    return PredictionResponse(
        classification=result['classification'],
        confidence=result['confidence'],
        probability=result['probability'],
        prediction=result['prediction'],
        recommendations=recommendations,
        top_obstacles=top_obstacles,
        risk_level=risk_level
    )


def generate_recommendations(features: Dict[str, float], result: Dict[str, Any]) -> List[str]:
    """Generate actionable recommendations based on the prediction."""
    recommendations = []
    
    # Find top 3 obstacles
    sorted_features = sorted(features.items(), key=lambda x: x[1], reverse=True)
    top_3 = sorted_features[:3]
    
    if result['classification'] == 'Low FDI':
        recommendations.append(f"⚠️ Current business environment may discourage foreign investment (Confidence: {result['confidence']:.1f}%)")
        recommendations.append("🎯 Focus on improving the following key areas:")
        
        for feature, value in top_3:
            if value > 25:
                recommendations.append(f"   • {feature}: Reduce from {value:.1f}% to below 20%")
        
        # Specific recommendations based on high obstacles
        if features['Corruption'] > 30:
            recommendations.append("🔍 Strengthen anti-corruption measures and transparency")
        if features['Political instability'] > 30:
            recommendations.append("🏛️ Focus on political stability and policy consistency")
        if features['Access to finance'] > 30:
            recommendations.append("💰 Improve access to finance through banking reforms")
        if features['Electricity'] > 30:
            recommendations.append("⚡ Invest in reliable electricity infrastructure")
        if features['Tax rates'] > 35:
            recommendations.append("💼 Review tax rates to remain competitive")
            
    else:  # High FDI
        recommendations.append(f"✅ Business environment is favorable for foreign investment (Confidence: {result['confidence']:.1f}%)")
        recommendations.append("🎯 Maintain competitive advantages:")
        
        # Find areas that are doing well
        low_obstacles = [(k, v) for k, v in features.items() if v < 15]
        if low_obstacles:
            recommendations.append("   • Continue maintaining low obstacles in:")
            for feature, value in low_obstacles[:3]:
                recommendations.append(f"     - {feature} ({value:.1f}%)")
        
        # Still highlight areas for improvement
        if top_3[0][1] > 30:
            recommendations.append(f"⚡ Consider reducing: {top_3[0][0]} ({top_3[0][1]:.1f}%)")
    
    return recommendations


def get_top_obstacles(features: Dict[str, float]) -> List[ObstacleItem]:
    """Get the top 5 business obstacles."""
    sorted_features = sorted(features.items(), key=lambda x: x[1], reverse=True)
    return [ObstacleItem(name=name, value=value) for name, value in sorted_features[:5]]


def assess_risk_level(features: Dict[str, float]) -> str:
    """Assess overall risk level based on obstacles."""
    avg_obstacle = sum(features.values()) / len(features)
    
    if avg_obstacle < 10:
        return "Low Risk"
    elif avg_obstacle < 20:
        return "Moderate Risk"
    elif avg_obstacle < 30:
        return "High Risk"
    else:
        return "Very High Risk"


@app.get("/api/model-info")
async def model_info():
    """Get information about the prediction model."""
    pred = get_predictor()
    return pred.get_model_info()


@app.get("/health")
async def health_check():
    """Health check endpoint for cloud deployment."""
    return {"status": "healthy", "service": "FDI Predictor API"}


if __name__ == "__main__":
    # Run the application
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
