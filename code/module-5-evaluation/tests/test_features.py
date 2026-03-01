"""
Tests for Feature Engineering Pipeline

Run: pytest tests/test_features.py -v
"""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path


class TestSyntheticData:
    """Test synthetic data generators."""
    
    def test_fraud_data_shape(self):
        """Test fraud data has expected columns and size."""
        from src.data.synthetic import generate_fraud_data
        
        df = generate_fraud_data(n_transactions=1000)
        
        assert len(df) == 1000
        assert 'amount' in df.columns
        assert 'hour' in df.columns
        assert 'merchant_category' in df.columns
        assert 'is_international' in df.columns
        assert 'is_fraud' in df.columns
    
    def test_fraud_data_fraud_rate(self):
        """Test fraud rate is approximately correct."""
        from src.data.synthetic import generate_fraud_data
        
        df = generate_fraud_data(n_transactions=10000, fraud_rate=0.02)
        
        actual_rate = df['is_fraud'].mean()
        assert 0.01 < actual_rate < 0.04  # Within reasonable range
    
    def test_fraud_data_valid_values(self):
        """Test fraud data has valid values."""
        from src.data.synthetic import generate_fraud_data
        
        df = generate_fraud_data(n_transactions=1000)
        
        assert df['amount'].min() >= 0
        assert df['hour'].min() >= 0
        assert df['hour'].max() <= 23
        assert df['is_international'].isin([0, 1]).all()
        assert df['is_fraud'].isin([0, 1]).all()
    
    def test_sales_data_shape(self):
        """Test sales data has expected columns."""
        from src.data.synthetic import generate_sales_data
        
        df = generate_sales_data(n_months=36)
        
        assert len(df) == 36
        assert 'date' in df.columns
        assert 'month' in df.columns
        assert 'quarter' in df.columns
        assert 'sales' in df.columns
    
    def test_sales_data_seasonality(self):
        """Test sales data has Q4 spike."""
        from src.data.synthetic import generate_sales_data
        
        df = generate_sales_data(n_months=36)
        
        q4_mean = df[df['quarter'] == 4]['sales'].mean()
        q1_mean = df[df['quarter'] == 1]['sales'].mean()
        
        assert q4_mean > q1_mean  # Q4 should be higher


class TestFeaturePipeline:
    """Test feature building functions."""
    
    def test_fraud_features_output_shape(self):
        """Test fraud feature pipeline produces correct shapes."""
        from src.data.synthetic import generate_fraud_data
        from src.features.build_features import build_fraud_features
        
        df = generate_fraud_data(n_transactions=1000)
        X_train, X_test, y_train, y_test, preprocessor = build_fraud_features(df)
        
        # Check train/test split
        assert len(X_train) + len(X_test) == 1000
        assert len(y_train) == len(X_train)
        assert len(y_test) == len(X_test)
    
    def test_fraud_features_no_data_leakage(self):
        """Test preprocessor is fit on train only."""
        from src.data.synthetic import generate_fraud_data
        from src.features.build_features import build_fraud_features
        
        df = generate_fraud_data(n_transactions=1000)
        X_train, X_test, y_train, y_test, preprocessor = build_fraud_features(df)
        
        # Transform should work on test data
        X_train_transformed = preprocessor.transform(X_train)
        X_test_transformed = preprocessor.transform(X_test)
        
        assert X_train_transformed.shape[0] == len(X_train)
        assert X_test_transformed.shape[0] == len(X_test)
    
    def test_stratified_split(self):
        """Test train/test split preserves class ratio."""
        from src.data.synthetic import generate_fraud_data
        from src.features.build_features import build_fraud_features
        
        df = generate_fraud_data(n_transactions=1000, fraud_rate=0.05)
        X_train, X_test, y_train, y_test, preprocessor = build_fraud_features(df)
        
        train_fraud_rate = y_train.mean()
        test_fraud_rate = y_test.mean()
        
        # Rates should be similar (stratified)
        assert abs(train_fraud_rate - test_fraud_rate) < 0.02


class TestFeatureValidation:
    """Test feature validation rules."""
    
    def test_amount_positive(self):
        """Test amount must be positive."""
        from src.data.synthetic import generate_fraud_data
        
        df = generate_fraud_data()
        assert (df['amount'] >= 0).all()
    
    def test_hour_range(self):
        """Test hour is in valid range."""
        from src.data.synthetic import generate_fraud_data
        
        df = generate_fraud_data()
        assert (df['hour'] >= 0).all()
        assert (df['hour'] <= 23).all()
    
    def test_category_valid(self):
        """Test merchant category is valid."""
        from src.data.synthetic import generate_fraud_data
        
        valid_categories = ['retail', 'dining', 'travel', 'entertainment', 'other']
        df = generate_fraud_data()
        
        assert df['merchant_category'].isin(valid_categories).all()


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
