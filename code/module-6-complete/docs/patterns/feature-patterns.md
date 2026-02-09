# Feature Engineering Patterns

> Reference guide for common feature engineering patterns in this project.
> 
> 💡 **Progressive Disclosure:** ml-advisor points here when you ask about feature engineering.

---

## Time-Based Features

### Cyclical Encoding (for periodic features)

Use for features that cycle (hours, days, months):

```python
import numpy as np

# Month (1-12) → cyclical features
df['month_sin'] = np.sin(2 * np.pi * df['month'] / 12)
df['month_cos'] = np.cos(2 * np.pi * df['month'] / 12)

# Hour (0-23) → cyclical features
df['hour_sin'] = np.sin(2 * np.pi * df['hour'] / 24)
df['hour_cos'] = np.cos(2 * np.pi * df['hour'] / 24)

# Day of week (0-6) → cyclical features
df['dow_sin'] = np.sin(2 * np.pi * df['day_of_week'] / 7)
df['dow_cos'] = np.cos(2 * np.pi * df['day_of_week'] / 7)
```

**Why:** Linear models can't learn that December (12) is close to January (1). Cyclical encoding fixes this.

### Binary Indicators

```python
df['is_weekend'] = (df['day_of_week'] >= 5).astype(int)
df['is_q4'] = (df['quarter'] == 4).astype(int)
df['is_holiday_season'] = df['month'].isin([11, 12]).astype(int)
df['is_business_hours'] = df['hour'].between(9, 17).astype(int)
```

### Lag Features (for time series)

```python
# Previous values
df['sales_lag_1'] = df['sales'].shift(1)
df['sales_lag_12'] = df['sales'].shift(12)  # Same month last year

# Rolling statistics
df['sales_rolling_3m'] = df['sales'].rolling(3).mean()
df['sales_rolling_12m_std'] = df['sales'].rolling(12).std()
```

---

## Categorical Encoding

### One-Hot Encoding (sklearn)

```python
from sklearn.preprocessing import OneHotEncoder

encoder = OneHotEncoder(drop='first', sparse_output=False)
encoded = encoder.fit_transform(df[['category']])
```

**When to use:** Few categories (<10), no ordinal relationship.

### Label Encoding

```python
from sklearn.preprocessing import LabelEncoder

encoder = LabelEncoder()
df['category_encoded'] = encoder.fit_transform(df['category'])
```

**When to use:** Tree-based models, ordinal categories.

### Target Encoding (for high cardinality)

```python
# Mean target per category
target_means = df.groupby('category')['target'].mean()
df['category_target_encoded'] = df['category'].map(target_means)
```

**When to use:** Many categories (>20), careful of data leakage.

---

## Numeric Transformations

### Scaling Options

```python
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler

# StandardScaler: mean=0, std=1
# Use for: Most algorithms, normally distributed data
scaler = StandardScaler()

# MinMaxScaler: range [0, 1]
# Use for: Neural networks, bounded features
scaler = MinMaxScaler()

# RobustScaler: uses median and IQR
# Use for: Data with outliers
scaler = RobustScaler()
```

### Log Transform (for skewed data)

```python
import numpy as np

# For right-skewed data (like amounts)
df['amount_log'] = np.log1p(df['amount'])  # log(1+x) handles zeros
```

### Binning

```python
# Equal-width bins
df['amount_bin'] = pd.cut(df['amount'], bins=5, labels=['very_low', 'low', 'medium', 'high', 'very_high'])

# Quantile bins (equal frequency)
df['amount_quantile'] = pd.qcut(df['amount'], q=5, labels=False)
```

---

## Pipeline Pattern

Always use sklearn Pipeline for reproducibility:

```python
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

# Define column groups
numeric_features = ['amount', 'hour']
categorical_features = ['merchant_category']
passthrough_features = ['is_international']

# Create preprocessor
preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numeric_features),
        ('cat', OneHotEncoder(drop='first', sparse_output=False), categorical_features),
        ('pass', 'passthrough', passthrough_features),
    ],
    remainder='drop'  # Drop unlisted columns
)

# Fit on training data ONLY
preprocessor.fit(X_train)

# Transform both sets
X_train_processed = preprocessor.transform(X_train)
X_test_processed = preprocessor.transform(X_test)
```

**Why Pipeline:**
1. Prevents data leakage (fit on train only)
2. Reproducible transforms
3. Easy to save/load for production

---

## Common Mistakes

### ❌ Data Leakage

```python
# WRONG: Fitting on all data
scaler.fit(df[['amount']])

# RIGHT: Fit on training data only
scaler.fit(X_train[['amount']])
```

### ❌ Encoding Test Categories Not in Train

```python
# WRONG: Will fail if test has new categories
encoder.transform(X_test)

# RIGHT: Handle unknown categories
encoder = OneHotEncoder(handle_unknown='ignore')
```

### ❌ Forgetting to Transform Target

```python
# For regression with skewed target:
y_train_log = np.log1p(y_train)
model.fit(X_train, y_train_log)

# Don't forget to inverse transform predictions!
y_pred = np.expm1(model.predict(X_test))
```

---

## Feature Engineering Checklist

- [ ] Identify numeric vs categorical columns
- [ ] Check for missing values
- [ ] Check for outliers (use RobustScaler if needed)
- [ ] Encode cyclical features (time, day, month)
- [ ] Create binary indicators where meaningful
- [ ] One-hot encode low-cardinality categoricals
- [ ] Scale numeric features
- [ ] Wrap in Pipeline
- [ ] Fit on train only, transform both
- [ ] Save preprocessor for production

---

## Project-Specific Patterns

### Fraud Detection Features

```python
# Amount features
df['amount_log'] = np.log1p(df['amount'])
df['is_large_amount'] = (df['amount'] > 500).astype(int)

# Time features
df['is_night'] = df['hour'].isin([0, 1, 2, 3, 4, 5]).astype(int)
df['is_business_hours'] = df['hour'].between(9, 17).astype(int)
```

### Sales Forecasting Features

```python
# Seasonal features
df['month_sin'] = np.sin(2 * np.pi * df['month'] / 12)
df['month_cos'] = np.cos(2 * np.pi * df['month'] / 12)
df['is_q4'] = (df['quarter'] == 4).astype(int)

# Trend features
df['months_since_start'] = range(len(df))
```

---

*See `src/features/build_features.py` for implementation.*
