"""
Prediction Interface for API Integration (Course 4)

This module provides the prediction interface that Course 4 will wrap in a Flask API.

Usage:
    from src.models.predict import FraudPredictor
    
    predictor = FraudPredictor()
    result = predictor.predict({
        'amount': 150.00,
        'merchant_category': 'retail',
        'hour': 14,
        'is_international': False
    })
"""

import joblib
import numpy as np
import pandas as pd
from pathlib import Path
from typing import Dict, Any, Optional


class FraudPredictor:
    """
    Production prediction interface for fraud detection.
    
    Loads model and preprocessor, validates inputs, returns predictions.
    
    Example:
        >>> predictor = FraudPredictor()
        >>> result = predictor.predict({
        ...     'amount': 150.00,
        ...     'merchant_category': 'retail',
        ...     'hour': 14,
        ...     'is_international': False
        ... })
        >>> print(result)
        {'prediction': 0, 'probability': 0.12, 'model_version': 'fraud_classifier_v1'}
    """
    
    def __init__(
        self,
        model_path: str = 'models/fraud_classifier_v1.pkl',
        preprocessor_path: str = 'data/features/fraud_preprocessor.pkl'
    ):
        self.model = joblib.load(model_path)
        self.preprocessor = joblib.load(preprocessor_path)
        self.model_version = Path(model_path).stem
        
        # Valid values for categorical features
        self.valid_categories = ['retail', 'dining', 'travel', 'entertainment', 'other']
    
    def predict(self, features: Dict[str, Any]) -> Dict[str, Any]:
        """
        Make a single prediction.
        
        Args:
            features: Dict with keys:
                - amount: float (transaction amount in USD)
                - merchant_category: str (one of valid_categories)
                - hour: int (0-23)
                - is_international: bool
        
        Returns:
            Dict with:
                - prediction: int (0=legitimate, 1=fraud)
                - probability: float (probability of fraud)
                - model_version: str
        
        Raises:
            ValueError: If required features missing or invalid
        """
        # Validate input
        self._validate_input(features)
        
        # Prepare feature DataFrame (preprocessor expects DataFrame)
        df = pd.DataFrame([{
            'amount': features['amount'],
            'hour': features['hour'],
            'merchant_category': features['merchant_category'],
            'is_international': int(features['is_international']),
        }])
        
        # Transform features
        X = self.preprocessor.transform(df)
        
        # Make prediction
        prediction = int(self.model.predict(X)[0])
        probability = float(self.model.predict_proba(X)[0][1])
        
        return {
            'prediction': prediction,
            'probability': round(probability, 4),
            'model_version': self.model_version
        }
    
    def predict_batch(self, features_list: list) -> list:
        """Make predictions for multiple transactions."""
        return [self.predict(f) for f in features_list]
    
    def _validate_input(self, features: Dict[str, Any]) -> None:
        """Validate input features."""
        required = ['amount', 'merchant_category', 'hour', 'is_international']
        missing = [f for f in required if f not in features]
        if missing:
            raise ValueError(f"Missing required features: {missing}")
        
        if features['amount'] < 0:
            raise ValueError("Amount must be non-negative")
        
        if features['merchant_category'] not in self.valid_categories:
            raise ValueError(
                f"Invalid merchant_category: {features['merchant_category']}. "
                f"Must be one of: {self.valid_categories}"
            )
        
        if not 0 <= features['hour'] <= 23:
            raise ValueError("Hour must be 0-23")


class SalesPredictor:
    """Prediction interface for sales regression."""
    
    def __init__(
        self,
        model_path: str = 'models/sales_regressor_v1.pkl',
        preprocessor_path: str = 'data/features/sales_preprocessor.pkl'
    ):
        self.model = joblib.load(model_path)
        self.preprocessor = joblib.load(preprocessor_path)
        self.model_version = Path(model_path).stem
    
    def predict(self, features: Dict[str, Any]) -> Dict[str, Any]:
        """Predict sales for a given month."""
        month = features['month']
        quarter = features.get('quarter', (month - 1) // 3 + 1)
        
        df = pd.DataFrame([{
            'month_sin': np.sin(2 * np.pi * month / 12),
            'month_cos': np.cos(2 * np.pi * month / 12),
            'is_q4': int(quarter == 4),
        }])
        
        X = self.preprocessor.transform(df)
        prediction = float(self.model.predict(X)[0])
        
        return {
            'predicted_sales': round(prediction, 2),
            'model_version': self.model_version
        }


# Convenience function for simple usage
def predict_fraud(features: Dict[str, Any], model_path: Optional[str] = None) -> Dict[str, Any]:
    """
    Stateless prediction function.
    
    Note: For high-throughput, use FraudPredictor class to avoid
    reloading model on each call.
    """
    kwargs = {'model_path': model_path} if model_path else {}
    predictor = FraudPredictor(**kwargs)
    return predictor.predict(features)


if __name__ == '__main__':
    # Example usage
    predictor = FraudPredictor()
    
    test_transaction = {
        'amount': 150.00,
        'merchant_category': 'retail',
        'hour': 14,
        'is_international': False
    }
    
    result = predictor.predict(test_transaction)
    print(f"Prediction: {result}")
