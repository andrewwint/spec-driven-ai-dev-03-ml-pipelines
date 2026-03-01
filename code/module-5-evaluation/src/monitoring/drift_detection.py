"""
Drift Detection for Production ML

Minimal drift detection templates. Customize for your needs.

🏢 Enterprise Context: In production ML, models degrade over time.
This module provides basic detection patterns.

Usage:
    from src.monitoring.drift_detection import check_feature_drift
    
    drift_report = check_feature_drift(current_data, baseline_stats)
"""

import pandas as pd
import numpy as np
from typing import Dict, Any, Optional
from pathlib import Path
import json


def compute_baseline_stats(df: pd.DataFrame, numeric_cols: list) -> Dict[str, Dict]:
    """
    Compute baseline statistics for drift detection.
    
    Call this on training data and save the results.
    
    Args:
        df: Training DataFrame
        numeric_cols: List of numeric column names
    
    Returns:
        Dict of {column: {mean, std, min, max, q25, q50, q75}}
    """
    stats = {}
    
    for col in numeric_cols:
        if col in df.columns:
            stats[col] = {
                'mean': float(df[col].mean()),
                'std': float(df[col].std()),
                'min': float(df[col].min()),
                'max': float(df[col].max()),
                'q25': float(df[col].quantile(0.25)),
                'q50': float(df[col].quantile(0.50)),
                'q75': float(df[col].quantile(0.75)),
            }
    
    return stats


def save_baseline_stats(stats: Dict, output_path: str = 'data/baseline_stats.json'):
    """Save baseline statistics to disk."""
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w') as f:
        json.dump(stats, f, indent=2)
    print(f"Baseline stats saved to {output_path}")


def load_baseline_stats(path: str = 'data/baseline_stats.json') -> Dict:
    """Load baseline statistics from disk."""
    with open(path, 'r') as f:
        return json.load(f)


def check_feature_drift(
    current_data: pd.DataFrame,
    baseline_stats: Dict[str, Dict],
    z_threshold: float = 2.0
) -> Dict[str, Any]:
    """
    Check for feature drift using z-score method.
    
    Compares current feature distributions to training baseline.
    
    Args:
        current_data: Recent production data
        baseline_stats: Stats from compute_baseline_stats()
        z_threshold: Z-score threshold for drift alert (default: 2.0)
    
    Returns:
        Dict with drift report for each feature
    
    Example:
        >>> baseline = load_baseline_stats()
        >>> report = check_feature_drift(recent_transactions, baseline)
        >>> for feature, info in report.items():
        ...     if info['status'] == 'DRIFT':
        ...         print(f"⚠️ Drift detected in {feature}")
    """
    drift_report = {}
    
    for feature, stats in baseline_stats.items():
        if feature not in current_data.columns:
            drift_report[feature] = {'status': 'MISSING', 'message': 'Feature not in current data'}
            continue
        
        current_mean = current_data[feature].mean()
        baseline_mean = stats['mean']
        baseline_std = stats['std']
        
        # Avoid division by zero
        if baseline_std == 0:
            z_score = 0 if current_mean == baseline_mean else float('inf')
        else:
            z_score = abs(current_mean - baseline_mean) / baseline_std
        
        if z_score > z_threshold:
            status = 'DRIFT'
            message = f'Mean shifted from {baseline_mean:.2f} to {current_mean:.2f}'
        else:
            status = 'OK'
            message = 'Within expected range'
        
        drift_report[feature] = {
            'status': status,
            'z_score': round(z_score, 3),
            'baseline_mean': round(baseline_mean, 2),
            'current_mean': round(current_mean, 2),
            'message': message
        }
    
    return drift_report


def check_prediction_drift(
    recent_predictions: np.ndarray,
    baseline_positive_rate: float,
    threshold: float = 0.05
) -> Dict[str, Any]:
    """
    Check if prediction distribution has shifted.
    
    For classification: compares positive class rate.
    
    Args:
        recent_predictions: Array of recent predictions (0/1)
        baseline_positive_rate: Positive rate from training
        threshold: Allowed deviation (default: 5%)
    
    Returns:
        Drift report
    """
    current_rate = np.mean(recent_predictions)
    deviation = abs(current_rate - baseline_positive_rate)
    
    if deviation > threshold:
        status = 'DRIFT'
        message = f'Positive rate changed from {baseline_positive_rate:.2%} to {current_rate:.2%}'
    else:
        status = 'OK'
        message = 'Prediction distribution stable'
    
    return {
        'status': status,
        'baseline_rate': round(baseline_positive_rate, 4),
        'current_rate': round(current_rate, 4),
        'deviation': round(deviation, 4),
        'message': message
    }


def generate_drift_report(feature_drift: Dict, prediction_drift: Dict) -> str:
    """Generate markdown drift report."""
    report = f"""# Drift Detection Report

**Timestamp:** {pd.Timestamp.now().isoformat()}

## Feature Drift

| Feature | Status | Z-Score | Baseline | Current |
|---------|--------|---------|----------|---------|
"""
    
    for feature, info in feature_drift.items():
        status_icon = '⚠️' if info['status'] == 'DRIFT' else '✅'
        report += f"| {feature} | {status_icon} {info['status']} | {info.get('z_score', 'N/A')} | {info.get('baseline_mean', 'N/A')} | {info.get('current_mean', 'N/A')} |\n"
    
    report += f"""
## Prediction Drift

- **Status:** {'⚠️ ' + prediction_drift['status'] if prediction_drift['status'] == 'DRIFT' else '✅ OK'}
- **Baseline positive rate:** {prediction_drift['baseline_rate']:.2%}
- **Current positive rate:** {prediction_drift['current_rate']:.2%}
- **Message:** {prediction_drift['message']}

## Recommendations

"""
    
    # Add recommendations based on drift
    has_drift = any(info['status'] == 'DRIFT' for info in feature_drift.values())
    has_pred_drift = prediction_drift['status'] == 'DRIFT'
    
    if has_drift or has_pred_drift:
        report += "- 🔴 **Drift detected** — consider retraining the model\n"
        report += "- Review retraining triggers in experiment proposal\n"
    else:
        report += "- ✅ No significant drift detected\n"
        report += "- Continue monitoring at scheduled intervals\n"
    
    return report


if __name__ == '__main__':
    # Example usage
    from src.data.synthetic import generate_fraud_data
    
    # Simulate baseline (training data)
    print("Computing baseline stats...")
    baseline_df = generate_fraud_data(n_transactions=10000, random_state=42)
    baseline_stats = compute_baseline_stats(baseline_df, ['amount', 'hour'])
    save_baseline_stats(baseline_stats)
    
    # Simulate production data with drift
    print("\nSimulating production data with drift...")
    prod_df = generate_fraud_data(n_transactions=1000, random_state=99)
    prod_df['amount'] = prod_df['amount'] * 1.5  # Simulate amount inflation
    
    # Check for drift
    feature_drift = check_feature_drift(prod_df, baseline_stats)
    prediction_drift = check_prediction_drift(
        prod_df['is_fraud'].values,
        baseline_positive_rate=0.02
    )
    
    # Generate report
    report = generate_drift_report(feature_drift, prediction_drift)
    print(report)
