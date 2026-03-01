# Experiment: Seasonal Sales Regression Baseline

**Date:** 2025-02-01
**Author:** ML Team
**Status:** [x] Proposed → [x] Approved → [x] Running → [x] Complete

## Hypothesis

If we use time-based features (month, quarter, trend) with a linear model, we can predict monthly sales with R² > 0.60, because sales follow predictable seasonal patterns.

## Data Requirements

| Requirement | Value |
|-------------|-------|
| Dataset | Synthetic sales data (36 months) |
| Size | 36 rows |
| Features | month, quarter, year, seasonal indicators |
| Target | sales |
| Train/Test Split | 80/20 (time-ordered, no shuffle) |

## Success Criteria

| Metric | Threshold | Rationale |
|--------|-----------|-----------|
| R² | > 0.60 | Explains majority of variance |
| RMSE | < 2000 | Error within ~15% of mean sales |

**Primary metric:** R² (captures overall model fit)

## Approach

### Model
- **Algorithm:** LinearRegression (baseline), then RandomForestRegressor
- **Hyperparameters:** Default for baseline

### Validation
- **Method:** Time-series split (no shuffle to preserve temporal order)
- **Holdout:** Last 20% of data (most recent months)

### Features
- `month_sin`, `month_cos`: Cyclical encoding of month
- `is_q4`: Binary indicator for Q4 (holiday season)
- Future: Add lag features if baseline underperforms

## Retraining Triggers

### Scheduled Review
- **Frequency:** Quarterly (aligned with business planning)
- **Owner:** Analytics team

### Threshold Triggers
| Metric | Warning | Critical | Action |
|--------|---------|----------|--------|
| R² | < 0.55 | < 0.40 | Investigate data changes |
| RMSE | > 2500 | > 3500 | Check for outlier months |

### Event Triggers
- [ ] New product line launch
- [ ] Major economic shift
- [ ] Business model change

### Escalation Path
1. Warning: Schedule investigation in next sprint
2. Critical: Immediate analysis, consider retraining
3. Emergency: Fall back to simple moving average

## Rollback Plan

- **Previous model:** None (first version)
- **Fallback:** 3-month moving average

## Resource Estimates

| Resource | Estimate |
|----------|----------|
| Training time | < 1 minute |
| Compute cost | Negligible |
| Engineering time | 2 hours |

## Not Included

- [ ] External economic indicators
- [ ] Product-level forecasting
- [ ] Deep learning approaches
- [ ] Real-time prediction API

## Results

### Metrics Achieved
| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| R² | > 0.60 | 0.74 | ✅ |
| RMSE | < 2000 | 1,250 | ✅ |

### Key Findings
- Seasonal patterns clearly captured by cyclical features
- Q4 indicator significantly improves predictions
- Linear model sufficient for this use case

### Decision
- [x] Approve for deployment
- [ ] Requires iteration
- [ ] Rejected

### Next Steps
- Document model in model card
- Prepare API contract for Course 4
- Set up quarterly review cadence
