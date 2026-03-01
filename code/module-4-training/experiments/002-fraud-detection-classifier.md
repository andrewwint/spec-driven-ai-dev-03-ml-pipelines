# Experiment: Fraud Detection Classifier

**Date:** 2025-02-01
**Author:** ML Team
**Status:** [x] Proposed → [x] Approved → [x] Running → [x] Complete

## Hypothesis

If we use transaction features (amount, time, category) with a balanced Random Forest, we can detect fraud with F1 > 0.60 and Recall > 0.55, because fraudulent transactions exhibit distinct patterns.

## Data Requirements

| Requirement | Value |
|-------------|-------|
| Dataset | Synthetic fraud data |
| Size | 10,000 transactions |
| Features | amount, hour, merchant_category, is_international |
| Target | is_fraud (binary: 0=legitimate, 1=fraud) |
| Train/Test Split | 80/20, stratified |
| Class Balance | ~2% fraud (imbalanced) |

## Success Criteria

| Metric | Threshold | Rationale |
|--------|-----------|-----------|
| F1 | > 0.60 | Balance precision and recall |
| Recall | > 0.55 | Must catch majority of fraud |
| Precision | > 0.50 | Avoid excessive false alarms |

**Primary metric:** F1 (balances catching fraud vs. false alarms)

⚠️ **Note:** Accuracy is NOT a success metric — with 2% fraud, always predicting "not fraud" gets 98% accuracy while catching zero fraud.

## Approach

### Model
- **Algorithm:** RandomForestClassifier
- **Hyperparameters:**
  - `n_estimators`: 100
  - `class_weight`: 'balanced' (handles imbalance)
  - `random_state`: 42

### Validation
- **Method:** 5-fold cross-validation, stratified
- **Holdout:** 20% test set, stratified

### Features
- `amount`: Transaction amount (scaled)
- `hour`: Hour of transaction (0-23)
- `merchant_category`: One-hot encoded
- `is_international`: Binary flag

### Class Imbalance Strategy
- Using `class_weight='balanced'` to penalize missing fraud more
- Stratified splits to preserve class ratio
- Evaluating with recall, not just accuracy

## Retraining Triggers

### Scheduled Review
- **Frequency:** Monthly (fraud patterns evolve quickly)
- **Owner:** Fraud analytics team

### Threshold Triggers
| Metric | Warning | Critical | Action |
|--------|---------|----------|--------|
| Recall | < 0.50 | < 0.40 | Missing too much fraud |
| Precision | < 0.40 | < 0.30 | Too many false alarms |
| F1 | < 0.55 | < 0.45 | Overall degradation |

### Event Triggers
- [ ] New fraud ring detected
- [ ] Product launch (new transaction types)
- [ ] Geographic expansion
- [ ] Payment method changes

### Escalation Path
1. Warning: Investigate in next sprint, prepare retraining
2. Critical: Immediate retraining, notify stakeholders
3. Emergency: Lower threshold temporarily, escalate to rules-based system

## Rollback Plan

- **Previous model:** None (first version)
- **Rollback command:** `make rollback MODEL=v0`
- **Fallback:** Rules-based system (flag transactions > $1000 international)

## Resource Estimates

| Resource | Estimate |
|----------|----------|
| Training time | 2 minutes |
| Compute cost | ~$0.10 |
| Engineering time | 4 hours |

## Not Included

- [ ] Real-time streaming predictions
- [ ] Customer behavior history
- [ ] Network/graph features
- [ ] Deep learning approaches
- [ ] SMOTE or synthetic oversampling

## Results

### Metrics Achieved
| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| F1 | > 0.60 | 0.71 | ✅ |
| Recall | > 0.55 | 0.68 | ✅ |
| Precision | > 0.50 | 0.75 | ✅ |

### Key Findings
- Random Forest with balanced weights handles imbalance well
- Amount and is_international are strongest predictors
- Hour of transaction has moderate predictive value
- Model catches 68% of fraud with 75% precision

### Trade-off Analysis
- Could increase recall by lowering prediction threshold
- Current threshold (0.5) balances fraud caught vs. false alarms
- Business decision: Is missing 32% of fraud acceptable?

### Decision
- [x] Approve for deployment
- [ ] Requires iteration
- [ ] Rejected

### Next Steps
- Create prediction interface (predict.py)
- Document in model card
- Prepare API contract for Course 4
- Set up monthly monitoring
