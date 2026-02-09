"""
Model Training Script

Usage:
    python src/models/train.py --experiment experiments/001-*.md --output models/model.pkl
"""

import argparse
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.model_selection import cross_val_score


def load_features(name: str) -> tuple:
    """Load preprocessed features from disk."""
    feature_dir = Path('data/features')
    
    X_train = pd.read_csv(feature_dir / f'{name}_X_train.csv')
    X_test = pd.read_csv(feature_dir / f'{name}_X_test.csv')
    y_train = pd.read_csv(feature_dir / f'{name}_y_train.csv').squeeze()
    y_test = pd.read_csv(feature_dir / f'{name}_y_test.csv').squeeze()
    preprocessor = joblib.load(feature_dir / f'{name}_preprocessor.pkl')
    
    return X_train, X_test, y_train, y_test, preprocessor


def train_classifier(X_train, y_train, model_type: str = 'random_forest') -> object:
    """Train a classification model with cross-validation."""
    
    if model_type == 'logistic_regression':
        model = LogisticRegression(
            class_weight='balanced',
            max_iter=1000,
            random_state=42
        )
    elif model_type == 'random_forest':
        model = RandomForestClassifier(
            n_estimators=100,
            class_weight='balanced',
            random_state=42,
            n_jobs=-1
        )
    else:
        raise ValueError(f"Unknown model type: {model_type}")
    
    # Cross-validation
    cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='f1')
    print(f"CV F1 scores: {cv_scores}")
    print(f"CV F1 mean: {cv_scores.mean():.3f} (+/- {cv_scores.std():.3f})")
    
    # Fit final model
    model.fit(X_train, y_train)
    
    return model


def train_regressor(X_train, y_train, model_type: str = 'random_forest') -> object:
    """Train a regression model with cross-validation."""
    
    if model_type == 'linear_regression':
        model = LinearRegression()
    elif model_type == 'random_forest':
        model = RandomForestRegressor(
            n_estimators=100,
            random_state=42,
            n_jobs=-1
        )
    else:
        raise ValueError(f"Unknown model type: {model_type}")
    
    # Cross-validation
    cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='r2')
    print(f"CV R² scores: {cv_scores}")
    print(f"CV R² mean: {cv_scores.mean():.3f} (+/- {cv_scores.std():.3f})")
    
    # Fit final model
    model.fit(X_train, y_train)
    
    return model


def save_model(model, output_path: str):
    """Save trained model to disk."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, output_path)
    print(f"Model saved to {output_path}")


def main():
    parser = argparse.ArgumentParser(description='Train ML models')
    parser.add_argument('--experiment', type=str, help='Experiment proposal file')
    parser.add_argument('--output', type=str, default='models/model.pkl')
    parser.add_argument('--problem', type=str, default='fraud',
                        choices=['fraud', 'sales'])
    parser.add_argument('--model-type', type=str, default='random_forest')
    args = parser.parse_args()
    
    print(f"Loading {args.problem} features...")
    X_train, X_test, y_train, y_test, preprocessor = load_features(args.problem)
    
    # Transform features
    X_train_transformed = preprocessor.transform(X_train)
    
    print(f"Training {args.model_type} model...")
    if args.problem == 'fraud':
        model = train_classifier(X_train_transformed, y_train, args.model_type)
    else:
        model = train_regressor(X_train_transformed, y_train, args.model_type)
    
    save_model(model, args.output)
    print("Training complete.")


if __name__ == '__main__':
    main()
