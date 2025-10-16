#!/usr/bin/env python3
"""
FDI Predictor - Foreign Direct Investment Classification Model for Web Application

This module provides a complete FDI prediction system using a pre-trained ensemble
of neural network models that achieved 91.7% accuracy.
"""

import os
import json
import joblib
import numpy as np
import warnings
from typing import Dict, List, Union, Any

# Suppress warnings
warnings.filterwarnings('ignore', category=UserWarning, module='sklearn')

try:
    import tensorflow as tf
    tf.get_logger().setLevel('ERROR')
except ImportError:
    tf = None


class FDIPredictor:
    """
    Foreign Direct Investment (FDI) Classification Predictor
    
    This class loads pre-trained neural network models and provides methods
    to predict FDI classification (High/Low) based on business obstacle features.
    """
    
    def __init__(self, models_dir: str = "models"):
        """Initialize the FDI Predictor by loading pre-trained models."""
        self.models_dir = models_dir
        self.models = []
        self.scaler = None
        self.feature_names = []
        self.metadata = {}
        
        if tf is None:
            raise ImportError("TensorFlow is required but not installed.")
        
        self._load_models()
        
    def _load_models(self):
        """Load all model components from saved files."""
        metadata_path = os.path.join(self.models_dir, "fdi_model_metadata.json")
        with open(metadata_path, 'r') as f:
            self.metadata = json.load(f)
        
        # Load neural network models
        for model_path in self.metadata['model_paths']:
            model = tf.keras.models.load_model(model_path)
            self.models.append(model)
        
        # Load scaler
        self.scaler = joblib.load(self.metadata['scaler_path'])
        
        # Load feature names
        with open(self.metadata['feature_names_path'], 'r') as f:
            self.feature_names = json.load(f)
        
    def get_core_features(self) -> List[str]:
        """Get the 15 core business obstacle features."""
        return [
            'Access to finance', 'Access to land', 'Business licenses and permits',
            'Corruption', 'Courts', 'Crime, theft and disorder', 'Customs and trade regulations',
            'Electricity', 'Inadequately educated workforce', 'Labor regulations',
            'Political instability', 'Practices of the informal sector',
            'Tax administration', 'Tax rates', 'Transportation'
        ]
    
    def _engineer_features_from_core(self, core_features: Dict[str, float]) -> np.ndarray:
        """Engineer all 48 features from the 15 core features."""
        core_names = self.get_core_features()
        core_values = [core_features[name] for name in core_names]
        core_array = np.array(core_values)
        
        features = []
        features.extend(core_values)  # Original 15
        
        # Interaction features (4)
        features.append(core_features['Corruption'] * core_features['Political instability'])
        features.append(core_features['Access to finance'] * core_features['Electricity'])
        features.append(core_features['Inadequately educated workforce'] * core_features['Labor regulations'])
        features.append(core_features['Tax administration'] + core_features['Tax rates'])
        
        # Ratio features (15)
        total_obstacles = sum(core_values) + 1e-8
        for value in core_values:
            features.append(value / total_obstacles)
            
        # Statistical features (4)
        features.append(np.mean(core_array))
        features.append(np.std(core_array))
        features.append(np.max(core_array))
        features.append(np.min(core_array))
        
        # Polynomial features (10)
        transport_ratio = core_features['Transportation'] / total_obstacles
        informal_ratio = core_features['Practices of the informal sector'] / total_obstacles
        
        features.append(transport_ratio * core_features['Transportation'])
        features.append(transport_ratio * core_features['Practices of the informal sector'])
        features.append(transport_ratio * informal_ratio)
        features.append(transport_ratio * core_features['Labor regulations'])
        features.append(core_features['Transportation'] * core_features['Practices of the informal sector'])
        features.append(core_features['Transportation'] * informal_ratio)
        features.append(core_features['Transportation'] * core_features['Labor regulations'])
        features.append(core_features['Practices of the informal sector'] * informal_ratio)
        features.append(core_features['Practices of the informal sector'] * core_features['Labor regulations'])
        features.append(informal_ratio * core_features['Labor regulations'])
        
        return np.array(features)
    
    def predict(self, features: Dict[str, float]) -> Dict[str, Any]:
        """
        Predict FDI classification for a single sample.
        
        Returns:
            Dictionary containing prediction, probability, classification, and confidence
        """
        # Convert core features to engineered features
        feature_array = self._engineer_features_from_core(features)
        feature_array = feature_array.reshape(1, -1)
        
        # Scale features
        scaled_features = self.scaler.transform(feature_array)
        
        # Get predictions from ensemble
        predictions = []
        for model in self.models:
            pred_proba = model.predict(scaled_features, verbose=0)
            predictions.append(pred_proba)
        
        # Average predictions
        ensemble_proba = np.mean(predictions, axis=0)[0][0]
        ensemble_pred = 1 if ensemble_proba > 0.5 else 0
        
        return {
            'prediction': int(ensemble_pred),
            'probability': float(ensemble_proba),
            'classification': 'High FDI' if ensemble_pred == 1 else 'Low FDI',
            'confidence': float(max(ensemble_proba, 1-ensemble_proba) * 100)
        }
    
    def get_model_info(self) -> Dict[str, Any]:
        """Get information about the loaded model."""
        return {
            'accuracy': self.metadata.get('accuracy', 'Unknown'),
            'num_models': len(self.models),
            'num_features': len(self.feature_names),
            'model_names': self.metadata.get('model_names', [])
        }
    
    def load_countries_from_csv(self, csv_path: str = "symmetry-supplementary.csv") -> List[Dict[str, Any]]:
        """Load country data from CSV file."""
        import pandas as pd
        
        if not os.path.exists(csv_path):
            return []
        
        df = pd.read_csv(csv_path)
        core_features = self.get_core_features()
        
        countries = []
        for idx, row in df.iterrows():
            country_data = {
                'country': row['Biggest Obstacle / Country'],
                'features': {col: float(row[col]) for col in core_features}
            }
            countries.append(country_data)
        
        return countries
