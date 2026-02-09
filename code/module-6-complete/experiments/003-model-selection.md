# Experiment: Model Selection — ROI Trade-off Analysis

**Date:** 2025-02-01
**Author:** ML Team
**Status:** [x] Complete

## Question

Which model best balances our requirements for production deployment?

---

## Candidates Evaluated

| Model | F1 | Recall | Precision | Latency (p95) | Interpretability | Training Time |
|-------|-----|--------|-----------|---------------|------------------|---------------|
| Logistic Regression | 0.62 | 0.58 | 0.67 | 5ms | High | 10 sec |
| Random Forest | 0.71 | 0.68 | 0.75 | 50ms | Medium | 2 min |
| XGBoost | 0.74 | 0.71 | 0.77 | 60ms | Low | 5 min |

---

## Trade-off Analysis

### 1. Performance vs. Interpretability

**Question:** Is the 12% F1 improvement (0.62 → 0.74) worth reduced interpretability?

| Model | F1 Gain | Interpretability | Can Explain Predictions? |
|-------|---------|------------------|--------------------------|
| Logistic Regression | Baseline | High | Yes, coefficients directly interpretable |
| Random Forest | +14% | Medium | Feature importance, but not per-prediction |
| XGBoost | +19% | Low | Requires SHAP values for explanation |

**Context:** 
- 🏢 If regulated industry: Interpretability matters for compliance
- If internal tool: Less important
- If customer-facing ("Why was I flagged?"): Medium-high importance

**Our context:** Internal fraud detection, can explain with feature importance.

**Verdict:** Medium interpretability acceptable.

### 2. Latency Requirements

**API SLA:** 200ms end-to-end
**Model latency budget:** ~100ms

| Model | Latency (p95) | Meets Budget? |
|-------|---------------|---------------|
| Logistic Regression | 5ms | ✅ Yes |
| Random Forest | 50ms | ✅ Yes |
| XGBoost | 60ms | ✅ Yes |

**Verdict:** All candidates meet latency requirements. Not a differentiator.

### 3. Maintenance Burden

**Team ML experience:** Mid-level (comfortable with sklearn, limited XGBoost tuning)

| Model | Complexity | Debug Difficulty | Hyperparameter Sensitivity |
|-------|------------|------------------|---------------------------|
| Logistic Regression | Low | Easy | Low |
| Random Forest | Medium | Moderate | Medium |
| XGBoost | High | Harder | High |

**Considerations:**
- Who maintains this after handoff?
- Can team debug issues without ML specialist?

**Verdict:** Random Forest is maintainable by current team.

### 4. Cost at Scale

**Daily predictions:** 100,000 transactions

| Model | Compute/Prediction | Daily Cost | Monthly Cost |
|-------|-------------------|------------|--------------|
| Logistic Regression | ~$0.0000001 | ~$0.01 | ~$0.30 |
| Random Forest | ~$0.000001 | ~$0.10 | ~$3.00 |
| XGBoost | ~$0.0000015 | ~$0.15 | ~$4.50 |

**Verdict:** Cost difference negligible at this scale.

---

## Decision Matrix Summary

| Factor | Weight | LR | RF | XGBoost | Notes |
|--------|--------|-----|-----|---------|-------|
| Performance (F1) | 30% | 6 | 8 | 9 | XGBoost best |
| Recall | 25% | 6 | 8 | 9 | Catching fraud critical |
| Interpretability | 20% | 9 | 7 | 5 | Need some explainability |
| Maintainability | 15% | 9 | 8 | 6 | Team skill matters |
| Latency | 5% | 9 | 9 | 9 | All pass |
| Cost | 5% | 9 | 9 | 9 | Negligible difference |
| **Weighted Score** | 100% | **7.2** | **7.9** | **7.8** | |

---

## Decision

**Selected model:** Random Forest

**Rationale:** 
1. Best balance of performance and maintainability
2. 14% F1 improvement over baseline with acceptable interpretability
3. Team can maintain without ML specialist
4. Feature importance provides sufficient explainability

**Trade-offs accepted:**
- Giving up 3% F1 vs. XGBoost for better maintainability
- Giving up full interpretability vs. Logistic Regression for better recall

**Review date:** 2025-05-01 (quarterly review)

---

## 🏢 Enterprise Context

> Model selection isn't just about accuracy. Consider:
> - **Total cost of ownership** (training + inference + maintenance)
> - **Team capabilities** (who debugs at 2am?)
> - **Compliance requirements** (can you explain predictions?)
> - **Operational complexity** (monitoring, retraining, rollback)

---

## Appendix: Evaluation Code

```python
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.model_selection import cross_val_score

models = {
    'Logistic Regression': LogisticRegression(class_weight='balanced'),
    'Random Forest': RandomForestClassifier(class_weight='balanced', n_estimators=100),
    'XGBoost': XGBClassifier(scale_pos_weight=50, n_estimators=100),
}

for name, model in models.items():
    scores = cross_val_score(model, X_train, y_train, cv=5, scoring='f1')
    print(f"{name}: F1 = {scores.mean():.3f} (+/- {scores.std():.3f})")
```
