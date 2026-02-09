# Model Card: Fraud Detection Classifier

## Overview

| Attribute | Value |
|-----------|-------|
| **Model Name** | fraud_classifier_v1 |
| **Model Type** | Random Forest Classifier |
| **Version** | 1.0 |
| **Training Date** | 2025-02-01 |
| **Last Evaluated** | 2025-02-01 |
| **Owner** | ML Team |

## Purpose

Real-time fraud scoring for transaction processing. Returns probability of fraud for individual transactions.

## Performance

| Metric | Value | Target | Status |
|--------|-------|--------|--------|
| F1 | 0.71 | > 0.60 | ✅ |
| Recall | 0.68 | > 0.55 | ✅ |
| Precision | 0.75 | > 0.50 | ✅ |
| Latency (p95) | 50ms | < 100ms | ✅ |

**Evaluation dataset:** 2,000 transactions (stratified holdout)

## Intended Use

### Primary Use Case
- Real-time fraud scoring via API
- Transaction processing systems
- Fraud alert generation

### Users
- Transaction processing service
- Fraud investigation team (via dashboard)

### Out of Scope
- Account-level fraud detection (different model)
- Identity theft detection
- Money laundering detection
- Decisions without human review for amounts > $10,000

## Inputs

### Required Features

| Feature | Type | Valid Values | Description |
|---------|------|--------------|-------------|
| `amount` | float | ≥ 0 | Transaction amount in USD |
| `merchant_category` | string | retail, dining, travel, entertainment, other | Merchant type |
| `hour` | int | 0-23 | Hour of transaction |
| `is_international` | bool | true/false | International transaction flag |

### Example Input
```json
{
  "amount": 150.00,
  "merchant_category": "retail",
  "hour": 14,
  "is_international": false
}
```

## Outputs

### Response Format
```json
{
  "prediction": 0,
  "probability": 0.12,
  "model_version": "fraud_classifier_v1"
}
```

| Field | Type | Description |
|-------|------|-------------|
| `prediction` | int | 0 = legitimate, 1 = fraud |
| `probability` | float | Fraud probability (0.0 to 1.0) |
| `model_version` | string | Model version identifier |

### Interpretation

| Probability | Risk Level | Suggested Action |
|-------------|------------|------------------|
| < 0.3 | Low | Auto-approve |
| 0.3 - 0.7 | Medium | Additional verification |
| > 0.7 | High | Manual review required |

## Limitations

### Known Limitations
- Trained on synthetic data (not production transactions)
- Limited to listed merchant categories
- No customer history features
- Geographic features not included

### Failure Modes
- **New merchant categories:** Will default to "other"
- **Extreme amounts:** May underpredict fraud for very large transactions
- **Adversarial attacks:** Not hardened against deliberate evasion

### Bias Considerations
- Model trained on category distribution that may not match all regions
- International flag may have different fraud rates by country
- Hour feature assumes single timezone

## Training Data

| Attribute | Value |
|-----------|-------|
| Dataset | Synthetic fraud data |
| Size | 10,000 transactions |
| Fraud rate | ~2% |
| Time period | Simulated |

### Class Distribution
- Legitimate: 98%
- Fraud: 2%

### Handling Imbalance
- `class_weight='balanced'` in Random Forest
- Stratified train/test split
- Evaluated with F1, not accuracy

## Maintenance

### Retraining Triggers
See `experiments/002-fraud-detection-classifier.md` for full details.

| Trigger | Threshold | Action |
|---------|-----------|--------|
| Scheduled | Monthly | Review performance |
| Recall | < 50% | Immediate retraining |
| Precision | < 40% | Investigate false alarms |

### Monitoring
- Track prediction distribution daily
- Compare to baseline fraud rate
- Alert on significant drift

### Escalation
- Contact: ML Team
- Slack: #ml-alerts
- Runbook: docs/runbooks/model-issues.md

## Ethical Considerations

### Fairness
- Model does not use protected attributes directly
- Merchant category may correlate with demographics
- Regular fairness audits recommended

### Privacy
- No PII used in features
- Transaction amounts are sensitive — handle per data policy

### Human Oversight
- High-value transactions require human review
- Model suggestions, not final decisions
- Appeals process available

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2025-02-01 | Initial release |

---

🏢 **Enterprise Context:** This model card follows industry best practices for model documentation. In regulated industries, this serves as part of your audit trail.
