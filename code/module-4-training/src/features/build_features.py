"""
Feature Engineering Pipeline

Usage:
    python src/features/build_features.py
    
    # Or import in code:
    from src.features.build_features import build_fraud_features
"""

import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.model_selection import train_test_split
import joblib


def build_fraud_features(df: pd.DataFrame) -> tuple:
    """
    Build features for fraud detection.
    
    Args:
        df: Raw transaction data with columns:
            amount, hour, merchant_category, is_international, is_fraud
    
    Returns:
        X_train, X_test, y_train, y_test, preprocessor
    """
    # Define feature columns
    numeric_features = ['amount', 'hour']
    categorical_features = ['merchant_category']
    passthrough_features = ['is_international']
    
    # Create preprocessing pipeline
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numeric_features),
            ('cat', OneHotEncoder(drop='first', sparse_output=False), categorical_features),
            ('pass', 'passthrough', passthrough_features),
        ],
        remainder='drop'
    )
    
    # Split features and target
    feature_cols = numeric_features + categorical_features + passthrough_features
    X = df[feature_cols]
    y = df['is_fraud']
    
    # Train/test split (stratified for imbalanced data)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Fit preprocessor on training data only
    preprocessor.fit(X_train)
    
    return X_train, X_test, y_train, y_test, preprocessor


def build_sales_features(df: pd.DataFrame) -> tuple:
    """
    Build features for sales regression.
    
    Args:
        df: Sales data with columns: date, month, quarter, year, sales
    
    Returns:
        X_train, X_test, y_train, y_test, preprocessor
    """
    # Create time-based features
    df = df.copy()
    df['month_sin'] = np.sin(2 * np.pi * df['month'] / 12)
    df['month_cos'] = np.cos(2 * np.pi * df['month'] / 12)
    df['is_q4'] = (df['quarter'] == 4).astype(int)
    
    # Define features
    numeric_features = ['month_sin', 'month_cos']
    passthrough_features = ['is_q4']
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numeric_features),
            ('pass', 'passthrough', passthrough_features),
        ],
        remainder='drop'
    )
    
    feature_cols = numeric_features + passthrough_features
    X = df[feature_cols]
    y = df['sales']
    
    # Time-series split (no shuffle)
    split_idx = int(len(df) * 0.8)
    X_train, X_test = X[:split_idx], X[split_idx:]
    y_train, y_test = y[:split_idx], y[split_idx:]
    
    preprocessor.fit(X_train)
    
    return X_train, X_test, y_train, y_test, preprocessor


def save_features(X_train, X_test, y_train, y_test, preprocessor, name: str):
    """Save processed features to disk."""
    output_dir = Path('data/features')
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Save as CSV for inspection
    pd.DataFrame(X_train).to_csv(output_dir / f'{name}_X_train.csv', index=False)
    pd.DataFrame(X_test).to_csv(output_dir / f'{name}_X_test.csv', index=False)
    pd.Series(y_train).to_csv(output_dir / f'{name}_y_train.csv', index=False)
    pd.Series(y_test).to_csv(output_dir / f'{name}_y_test.csv', index=False)
    
    # Save preprocessor
    joblib.dump(preprocessor, output_dir / f'{name}_preprocessor.pkl')
    
    print(f"Saved {name} features to {output_dir}")


def main():
    """Build all feature sets."""
    from src.data.synthetic import generate_fraud_data, generate_sales_data
    
    # Fraud detection features
    print("Building fraud detection features...")
    fraud_df = generate_fraud_data()
    X_train, X_test, y_train, y_test, preprocessor = build_fraud_features(fraud_df)
    save_features(X_train, X_test, y_train, y_test, preprocessor, 'fraud')
    
    # Sales regression features
    print("Building sales regression features...")
    sales_df = generate_sales_data()
    X_train, X_test, y_train, y_test, preprocessor = build_sales_features(sales_df)
    save_features(X_train, X_test, y_train, y_test, preprocessor, 'sales')
    
    print("Feature engineering complete.")


if __name__ == '__main__':
    main()
