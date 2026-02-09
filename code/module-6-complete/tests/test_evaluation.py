"""
Tests for Model Evaluation Pipeline

Run: pytest tests/test_evaluation.py -v
"""

import pytest
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression


class TestEvaluationMetrics:
    """Test evaluation metric calculations."""
    
    def test_classifier_metrics(self):
        """Test classification metrics are calculated correctly."""
        from src.evaluation.evaluate import evaluate_classifier
        
        # Create simple model
        np.random.seed(42)
        X = np.random.randn(100, 4)
        y = (X[:, 0] > 0).astype(int)
        
        model = LogisticRegression()
        model.fit(X, y)
        
        metrics = evaluate_classifier(model, X, y)
        
        assert 'accuracy' in metrics
        assert 'precision' in metrics
        assert 'recall' in metrics
        assert 'f1' in metrics
        
        # All metrics should be between 0 and 1
        for key, value in metrics.items():
            assert 0 <= value <= 1, f"{key} out of range: {value}"
    
    def test_regressor_metrics(self):
        """Test regression metrics are calculated correctly."""
        from src.evaluation.evaluate import evaluate_regressor
        
        # Create simple model
        np.random.seed(42)
        X = np.random.randn(100, 4)
        y = X[:, 0] * 2 + np.random.randn(100) * 0.1
        
        from sklearn.linear_model import LinearRegression
        model = LinearRegression()
        model.fit(X, y)
        
        metrics = evaluate_regressor(model, X, y)
        
        assert 'rmse' in metrics
        assert 'mae' in metrics
        assert 'r2' in metrics
        
        # R2 should be high for this simple case
        assert metrics['r2'] > 0.9


class TestSuccessCriteria:
    """Test success criteria checking."""
    
    def test_check_passing_criteria(self):
        """Test passing criteria detection."""
        from src.evaluation.evaluate import check_against_criteria
        
        results = {'f1': 0.75, 'recall': 0.70}
        criteria = {'f1': 0.60, 'recall': 0.55}
        
        status = check_against_criteria(results, criteria)
        
        assert status['f1']['pass'] is True
        assert status['recall']['pass'] is True
    
    def test_check_failing_criteria(self):
        """Test failing criteria detection."""
        from src.evaluation.evaluate import check_against_criteria
        
        results = {'f1': 0.50, 'recall': 0.45}
        criteria = {'f1': 0.60, 'recall': 0.55}
        
        status = check_against_criteria(results, criteria)
        
        assert status['f1']['pass'] is False
        assert status['recall']['pass'] is False
    
    def test_lower_is_better_metrics(self):
        """Test metrics where lower is better (RMSE, MAE)."""
        from src.evaluation.evaluate import check_against_criteria
        
        results = {'rmse': 1500, 'mae': 1000}
        criteria = {'rmse': 2000, 'mae': 1500}  # Thresholds are maximums
        
        status = check_against_criteria(results, criteria)
        
        assert status['rmse']['pass'] is True  # 1500 < 2000
        assert status['mae']['pass'] is True   # 1000 < 1500


class TestReportGeneration:
    """Test evaluation report generation."""
    
    def test_report_contains_metrics(self):
        """Test report includes all metrics."""
        from src.evaluation.evaluate import generate_report
        
        metrics = {'f1': 0.71, 'recall': 0.68, 'precision': 0.75}
        status = {
            'f1': {'threshold': 0.60, 'actual': 0.71, 'pass': True},
            'recall': {'threshold': 0.55, 'actual': 0.68, 'pass': True},
        }
        
        report = generate_report('models/test.pkl', 'experiments/test.md', metrics, status)
        
        assert '0.71' in report
        assert '0.68' in report
        assert 'PASSED' in report
    
    def test_report_shows_failures(self):
        """Test report highlights failures."""
        from src.evaluation.evaluate import generate_report
        
        metrics = {'f1': 0.50}
        status = {
            'f1': {'threshold': 0.60, 'actual': 0.50, 'pass': False},
        }
        
        report = generate_report('models/test.pkl', 'experiments/test.md', metrics, status)
        
        assert 'FAILED' in report
        assert 'f1' in report.lower()


class TestDriftDetection:
    """Test drift detection functions."""
    
    def test_baseline_stats_computation(self):
        """Test baseline statistics are computed correctly."""
        from src.monitoring.drift_detection import compute_baseline_stats
        import pandas as pd
        
        df = pd.DataFrame({
            'amount': [100, 200, 300, 400, 500],
            'hour': [10, 12, 14, 16, 18]
        })
        
        stats = compute_baseline_stats(df, ['amount', 'hour'])
        
        assert 'amount' in stats
        assert 'hour' in stats
        assert stats['amount']['mean'] == 300
        assert stats['hour']['mean'] == 14
    
    def test_drift_detection_no_drift(self):
        """Test no drift detected when distributions match."""
        from src.monitoring.drift_detection import check_feature_drift
        import pandas as pd
        
        baseline_stats = {
            'amount': {'mean': 100, 'std': 20}
        }
        
        current_data = pd.DataFrame({
            'amount': [95, 100, 105, 98, 102]
        })
        
        report = check_feature_drift(current_data, baseline_stats)
        
        assert report['amount']['status'] == 'OK'
    
    def test_drift_detection_with_drift(self):
        """Test drift detected when distributions differ."""
        from src.monitoring.drift_detection import check_feature_drift
        import pandas as pd
        
        baseline_stats = {
            'amount': {'mean': 100, 'std': 20}
        }
        
        # Significant shift in mean
        current_data = pd.DataFrame({
            'amount': [200, 210, 195, 205, 200]
        })
        
        report = check_feature_drift(current_data, baseline_stats, z_threshold=2.0)
        
        assert report['amount']['status'] == 'DRIFT'


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
