"""
Model Evaluation Script

Usage:
    python src/evaluation/evaluate.py --model models/fraud_classifier_v1.pkl --experiment experiments/002-fraud.md
"""

import argparse
import re
from datetime import datetime
from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    mean_squared_error, r2_score, mean_absolute_error,
    classification_report, confusion_matrix
)


def load_model_and_data(model_path: str, problem: str = 'fraud'):
    """Load model and test data."""
    model = joblib.load(model_path)
    
    feature_dir = Path('data/features')
    X_test = pd.read_csv(feature_dir / f'{problem}_X_test.csv')
    y_test = pd.read_csv(feature_dir / f'{problem}_y_test.csv').squeeze()
    preprocessor = joblib.load(feature_dir / f'{problem}_preprocessor.pkl')
    
    X_test_transformed = preprocessor.transform(X_test)
    
    return model, X_test_transformed, y_test


def evaluate_classifier(model, X_test, y_test) -> dict:
    """Evaluate classification model."""
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1] if hasattr(model, 'predict_proba') else None
    
    metrics = {
        'accuracy': accuracy_score(y_test, y_pred),
        'precision': precision_score(y_test, y_pred, zero_division=0),
        'recall': recall_score(y_test, y_pred, zero_division=0),
        'f1': f1_score(y_test, y_pred, zero_division=0),
    }
    
    # Detailed report
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    
    return metrics


def evaluate_regressor(model, X_test, y_test) -> dict:
    """Evaluate regression model."""
    y_pred = model.predict(X_test)
    
    metrics = {
        'rmse': mean_squared_error(y_test, y_pred, squared=False),
        'mae': mean_absolute_error(y_test, y_pred),
        'r2': r2_score(y_test, y_pred),
    }
    
    return metrics


def parse_success_criteria(experiment_path: str) -> dict:
    """Parse success criteria from experiment proposal."""
    # Simple parser - looks for table with Metric | Threshold
    criteria = {}
    
    try:
        content = Path(experiment_path).read_text()
        
        # Find success criteria table
        lines = content.split('\n')
        in_criteria = False
        
        for line in lines:
            if '## Success Criteria' in line:
                in_criteria = True
                continue
            if in_criteria and line.startswith('## '):
                break
            if in_criteria and '|' in line and not line.startswith('|--'):
                parts = [p.strip() for p in line.split('|') if p.strip()]
                if len(parts) >= 2 and parts[0].lower() not in ['metric', '']:
                    metric = parts[0].lower()
                    # Extract number from threshold
                    threshold_str = parts[1]
                    numbers = re.findall(r'[\d.]+', threshold_str)
                    if numbers:
                        criteria[metric] = float(numbers[0])
    except Exception as e:
        print(f"Warning: Could not parse experiment file: {e}")
    
    return criteria


def check_against_criteria(results: dict, criteria: dict) -> dict:
    """Check results against success criteria."""
    status = {}
    
    for metric, threshold in criteria.items():
        actual = results.get(metric)
        if actual is None:
            status[metric] = {'threshold': threshold, 'actual': 'N/A', 'pass': False}
            continue
        
        # For RMSE/MAE, lower is better
        if metric in ['rmse', 'mae']:
            passed = actual <= threshold
        else:
            passed = actual >= threshold
        
        status[metric] = {
            'threshold': threshold,
            'actual': round(actual, 4),
            'pass': passed
        }
    
    return status


def generate_report(model_path: str, experiment_path: str, metrics: dict, status: dict) -> str:
    """Generate evaluation report."""
    all_passed = all(s['pass'] for s in status.values()) if status else True
    
    report = f"""# Evaluation Report

**Model:** {model_path}
**Experiment:** {experiment_path}
**Timestamp:** {datetime.now().isoformat()}

## Results

| Metric | Value |
|--------|-------|
"""
    
    for metric, value in metrics.items():
        report += f"| {metric} | {value:.4f} |\n"
    
    if status:
        report += "\n## Success Criteria Check\n\n"
        report += "| Metric | Target | Actual | Status |\n"
        report += "|--------|--------|--------|--------|\n"
        
        for metric, data in status.items():
            icon = "✅" if data['pass'] else "❌"
            report += f"| {metric} | {data['threshold']} | {data['actual']} | {icon} |\n"
    
    report += f"\n## Overall: {'✅ PASSED' if all_passed else '❌ FAILED'}\n"
    
    if not all_passed:
        report += "\n## Failed Criteria\n"
        for metric, data in status.items():
            if not data['pass']:
                report += f"- **{metric}**: Got {data['actual']}, needed {data['threshold']}\n"
    
    return report


def main():
    parser = argparse.ArgumentParser(description='Evaluate ML models')
    parser.add_argument('--model', required=True, help='Path to model file')
    parser.add_argument('--experiment', help='Path to experiment proposal')
    parser.add_argument('--problem', default='fraud', choices=['fraud', 'sales'])
    parser.add_argument('--output', default='evaluation_report.md')
    args = parser.parse_args()
    
    print(f"Loading model: {args.model}")
    model, X_test, y_test = load_model_and_data(args.model, args.problem)
    
    print("Evaluating model...")
    if args.problem == 'fraud':
        metrics = evaluate_classifier(model, X_test, y_test)
    else:
        metrics = evaluate_regressor(model, X_test, y_test)
    
    print("\nMetrics:")
    for k, v in metrics.items():
        print(f"  {k}: {v:.4f}")
    
    # Check against criteria if experiment provided
    status = {}
    if args.experiment:
        criteria = parse_success_criteria(args.experiment)
        if criteria:
            status = check_against_criteria(metrics, criteria)
    
    # Generate report
    report = generate_report(args.model, args.experiment or 'N/A', metrics, status)
    
    Path(args.output).write_text(report)
    print(f"\nReport saved to {args.output}")
    
    # Exit with appropriate code
    all_passed = all(s['pass'] for s in status.values()) if status else True
    exit(0 if all_passed else 1)


if __name__ == '__main__':
    main()
