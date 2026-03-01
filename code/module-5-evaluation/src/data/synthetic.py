"""
Synthetic Data Generators for Course 3: ML Pipelines

Usage:
    from src.data.synthetic import generate_sales_data, generate_fraud_data
    
    sales_df = generate_sales_data(n_months=36)
    fraud_df = generate_fraud_data(n_transactions=10000)
"""

import pandas as pd
import numpy as np
from pathlib import Path


def generate_sales_data(
    n_months: int = 36,
    base_sales: float = 10000,
    random_state: int = 42
) -> pd.DataFrame:
    """Generate synthetic monthly sales with seasonal patterns."""
    np.random.seed(random_state)
    
    dates = pd.date_range(start='2021-01-01', periods=n_months, freq='ME')
    
    # Trend + seasonality + noise
    trend = np.linspace(base_sales, base_sales * 1.5, n_months)
    seasonal = np.array([-0.15, -0.10, 0.0, 0.05, 0.10, 0.05,
                         0.0, -0.05, 0.10, 0.15, 0.25, 0.35] * 4)[:n_months]
    noise = np.random.normal(0, base_sales * 0.05, n_months)
    
    sales = trend * (1 + seasonal) + noise
    
    return pd.DataFrame({
        'date': dates,
        'month': dates.month,
        'quarter': dates.quarter,
        'year': dates.year,
        'sales': sales.round(2)
    })


def generate_fraud_data(
    n_transactions: int = 10000,
    fraud_rate: float = 0.02,
    random_state: int = 42
) -> pd.DataFrame:
    """Generate synthetic transaction data with ~2% fraud."""
    np.random.seed(random_state)
    
    n_fraud = int(n_transactions * fraud_rate)
    n_legit = n_transactions - n_fraud
    
    categories = ['retail', 'dining', 'travel', 'entertainment', 'other']
    
    # Legitimate transactions
    legit = pd.DataFrame({
        'amount': np.random.lognormal(4, 1, n_legit).clip(1, 5000),
        'hour': np.random.choice(range(8, 22), n_legit),
        'merchant_category': np.random.choice(categories, n_legit,
                                              p=[0.35, 0.25, 0.15, 0.15, 0.10]),
        'is_international': np.random.choice([0, 1], n_legit, p=[0.9, 0.1]),
        'is_fraud': 0
    })
    
    # Fraud transactions (different patterns)
    fraud = pd.DataFrame({
        'amount': np.random.lognormal(6, 1.5, n_fraud).clip(100, 10000),
        'hour': np.random.choice(range(0, 24), n_fraud),
        'merchant_category': np.random.choice(categories, n_fraud,
                                              p=[0.20, 0.10, 0.40, 0.20, 0.10]),
        'is_international': np.random.choice([0, 1], n_fraud, p=[0.5, 0.5]),
        'is_fraud': 1
    })
    
    df = pd.concat([legit, fraud]).sample(frac=1, random_state=random_state)
    df['amount'] = df['amount'].round(2)
    return df.reset_index(drop=True)


def generate_churn_data(
    n_customers: int = 5000,
    random_state: int = 42
) -> pd.DataFrame:
    """Generate synthetic churn data."""
    np.random.seed(random_state)
    
    tenure = np.random.exponential(24, n_customers)
    monthly_charges = np.random.uniform(20, 100, n_customers)
    support_tickets = np.random.poisson(2, n_customers)
    
    # Churn probability
    score = -0.03 * tenure + 0.015 * monthly_charges + 0.15 * support_tickets
    churn_prob = 1 / (1 + np.exp(-score))
    churned = (np.random.random(n_customers) < churn_prob).astype(int)
    
    return pd.DataFrame({
        'tenure_months': tenure.round(1),
        'monthly_charges': monthly_charges.round(2),
        'total_charges': (tenure * monthly_charges).round(2),
        'support_tickets': support_tickets,
        'churned': churned
    })


def generate_all_datasets(output_dir: str = 'data/raw') -> dict:
    """Generate all synthetic datasets and save to disk."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    datasets = {
        'sales': generate_sales_data(),
        'fraud': generate_fraud_data(),
        'churn': generate_churn_data(),
    }
    
    for name, df in datasets.items():
        filepath = output_path / f'{name}_data.csv'
        df.to_csv(filepath, index=False)
        print(f"Saved {name}: {filepath} ({len(df)} rows)")
    
    return datasets


if __name__ == '__main__':
    generate_all_datasets()
