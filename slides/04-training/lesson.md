# Module 4: Model Training as Chunked Workflows

## Module 4: Model Training as Chunked Workflows
**Duration:** ~2 hours | **Tag:** `module-4-training`

### Learning Objectives
- Understand why scikit-learn is the industry standard for classical ML
- See scikit-learn pipelines as chunked, testable workflows
- Build the model-trainer agent
- Train real-world Regression and Classification models
- Use agents to explore model options

### Lessons

#### 4.1 Why scikit-learn? The Industry Standard (20 min)
**Content:**
- **scikit-learn is the industry standard for classical ML** — it's not just a library we're using, it's THE foundation that most ML practitioners learn and use daily
- Why scikit-learn dominates:
  - Consistent API: Every model uses `fit()`, `transform()`, `predict()`
  - Pipeline design: Built around the chunk-verify pattern
  - Battle-tested: 15+ years of production use
  - Ecosystem: Everything integrates with it

- The scikit-learn landscape:

| Tool | Use For | Relationship to sklearn |
|------|---------|------------------------|
| **scikit-learn** | Classical ML (regression, classification, clustering) | The foundation |
| **XGBoost/LightGBM** | Gradient boosting (often best for tabular data) | Follows sklearn API |
| **PyTorch/TensorFlow** | Deep learning, neural networks | Different paradigm |
| **HuggingFace** | Pre-trained models, NLP, fine-tuning | Uses sklearn patterns |

- **The fit/transform/predict pattern:**
```python
# This pattern is EVERYWHERE in ML
model.fit(X_train, y_train)      # Learn from data
model.predict(X_test)            # Apply learning

# Same pattern for preprocessing
scaler.fit(X_train)              # Learn parameters
scaler.transform(X_test)         # Apply transformation
```

**Key Point:**
> "scikit-learn's pipeline design IS the chunk-verify pattern. Every transformer and estimator follows the same interface — that's not an accident. When you learn sklearn, you learn the vocabulary of the entire ML ecosystem."

[📊 Diagram: scikit-learn's fit/transform/predict pattern]

---

#### 4.2 Regression: Predicting Seasonal Sales Trends (30 min)
**Content:**
- **Business problem:** Predict next quarter's sales based on historical patterns
- Using Course 2 data (or synthetic data if needed)
- Why this matters: Sales forecasting is one of the most common ML applications in business

**Example Conversation — Exploring Regression Options:**
```
Human: "I want to predict seasonal sales. What regression approaches 
should I consider?"

ml-advisor: "Great choice! Sales forecasting is one of the most common 
ML applications. For seasonal sales prediction, consider:

**Option 1: Linear Regression** (Start here)
- Pros: Simple, fast, highly interpretable
- Cons: Assumes linear relationships
- Best for: Baseline, understanding feature importance
- Coefficients tell you: "Each additional month of tenure = $X more sales"

**Option 2: Ridge/Lasso Regression**
- Pros: Handles many features without overfitting
- Cons: Still assumes linearity
- Best for: When you have 20+ features
- Ridge: Keeps all features, shrinks coefficients
- Lasso: Can zero out irrelevant features (built-in feature selection)

**Option 3: Random Forest Regressor**
- Pros: Captures non-linear patterns, handles interactions
- Cons: Less interpretable, slower
- Best for: When linear models underperform
- Bonus: Feature importance scores

**Option 4: Gradient Boosting (XGBoost/LightGBM)**
- Pros: Often best performance for tabular data
- Cons: Many hyperparameters, can overfit
- Best for: When you need maximum accuracy

**For seasonal data specifically, consider adding:**
- Time-based features: month, quarter, day_of_week
- Lag features: last_month_sales, same_month_last_year
- Rolling features: 3_month_average, 12_month_trend

**My recommendation:** Start with Linear Regression as your baseline. 
If R² < 0.6, try Random Forest. Document why in your experiment proposal.

Want me to help draft the experiment proposal for the baseline?"
```

> 💡 **Synthetic Data Option:** Using your own data? Great! Need sales data? Ask ml-advisor: *"Create synthetic monthly sales data with seasonal patterns for 3 years."* See Appendix E for more synthetic data examples.

- Experiment proposal: `experiments/001-seasonal-sales-regression.md`
- Train with cross-validation (time-series aware split)
- **Key insight:** The model choice is less important than the process

**Example Conversation — Understanding Results:**
```
Human: "My Linear Regression got R² = 0.72. Is that good?"

ml-advisor: "R² = 0.72 means your model explains 72% of the variance 
in sales — that's a solid baseline for sales forecasting!

**Context for interpretation:**
- R² > 0.9: Exceptional (rare for real-world sales data)
- R² 0.7-0.9: Good, model captures main patterns
- R² 0.5-0.7: Moderate, useful but room to improve
- R² < 0.5: Weak, might need more/better features

**Next questions to ask:**
1. What's your RMSE? (R² doesn't tell you magnitude of errors)
2. Are errors larger for certain months? (Seasonal bias)
3. What do the coefficients say? (Which features matter)

**Before trying a fancier model, check:**
- Did you include seasonal features (month, quarter)?
- Any obvious features you haven't tried?
- Is the linear assumption reasonable for your data?

Your experiment proposal set a threshold of R² > 0.6, so you've 
passed! Record this result and the coefficients in the proposal. 
Want to try Random Forest to see if non-linearity helps, or 
move to the classification problem?"
```

> 💡 **Progressive Disclosure:** Don't pick the "best" model upfront. Start simple (Linear Regression), measure, then try alternatives. Your experiment proposals document why you moved to more complex models.

[💻 Code: experiments/001-seasonal-sales-regression.md]
[📸 Screenshot: Training output with R² and RMSE scores]

---

#### 4.3 Classification: Fraud Detection (30 min)
**Content:**
- **Business problem:** Flag potentially fraudulent transactions
- Why fraud detection is a great classification example:
  - Class imbalance (few frauds vs. many legitimate)
  - Precision/recall trade-offs matter
  - Business cost of false positives vs. false negatives
  - Real-world stakes make metric selection concrete

**Example Conversation — Exploring Classification Options:**
```
Human: "I want to build a fraud detection classifier. What should I consider?"

ml-advisor: "Excellent choice! Fraud detection teaches you the most important 
classification concepts because the stakes are real. Here's what to consider:

**Challenge 1: Class Imbalance**
Your data probably has <5% fraud. This matters because:
- A model that always predicts "not fraud" gets 95% accuracy!
- You need metrics that account for imbalance

Solutions to explore:
- Stratified sampling (preserves ratio in train/test)
- Class weights (penalize missing fraud more)
- SMOTE (synthetic minority oversampling) — try in a later experiment

**Challenge 2: Metric Selection**
Accuracy is MISLEADING for imbalanced data. Instead focus on:

| Metric | Question It Answers | Fraud Context |
|--------|--------------------| --------------|
| Precision | Of flagged transactions, how many were fraud? | How annoyed are legitimate customers? |
| Recall | Of all fraud, how much did we catch? | How much money are we losing? |
| F1 | Balance of precision and recall | Overall performance |
| AUC-ROC | How well does the model rank fraud higher? | Model quality across thresholds |

**Challenge 3: Business Context**
Before choosing metrics, ask:
- Cost of missing fraud: $500 average fraudulent transaction
- Cost of false positive: Customer service call + annoyed customer
- Ratio matters: If fraud costs 100x false positives, optimize for recall

**Model Options:**
1. **Logistic Regression** — Interpretable, good baseline, probability scores
2. **Random Forest** — Handles imbalance well with class_weight='balanced'
3. **XGBoost** — Often top performer, but tune carefully to avoid overfitting

**My recommendation:** Start with Logistic Regression + class weights. 
Use F1 as your primary metric (balances precision/recall).
Set a recall floor (e.g., "must catch at least 80% of fraud").

Want me to help draft an experiment proposal that accounts for all this?"
```

> 💡 **Synthetic Data Option:** Need transaction data for fraud detection? Ask ml-advisor: *"Create synthetic transaction data with ~2% fraud rate, including amount, merchant_category, and time features."*

- Experiment proposal: `experiments/002-fraud-detection-classifier.md`
- Emphasis on evaluation metrics (not just accuracy)
- Handling class imbalance with stratified splits and class weights

**Example Conversation — Interpreting Classification Results:**
```
Human: "My fraud classifier got 94% accuracy but only 45% recall. What's wrong?"

ml-advisor: "This is the classic imbalanced classification trap! Let me break it down:

**What's happening:**
- 94% accuracy sounds great, but...
- If only 5% of transactions are fraud, predicting 'not fraud' for everything 
  gets you 95% accuracy!
- 45% recall means you're missing MORE THAN HALF of all fraud

**The confusion matrix tells the story:**
```
                 Predicted
              No Fraud | Fraud
Actual No Fraud:  950  |  10    (10 false alarms)
Actual Fraud:      28  |  22    (28 missed frauds!)
```

Your model is being conservative — it only flags obvious fraud.

**Options to improve recall:**

1. **Lower the threshold** (quick fix)
   ```python
   # Instead of predict(), use predict_proba()
   proba = model.predict_proba(X_test)[:, 1]
   predictions = (proba > 0.3).astype(int)  # Lower from 0.5
   ```
   Trade-off: More false positives, but catch more fraud

2. **Increase class weight** (retrain)
   ```python
   model = LogisticRegression(class_weight={0: 1, 1: 10})
   ```
   Tells model: Missing fraud is 10x worse than false alarm

3. **Try SMOTE** (new experiment)
   Generate synthetic fraud examples to balance training data

**For your experiment proposal:**
Your success criteria said 'recall > 60%'. You're at 45%, so this 
experiment FAILED the gate. Document this, then create a new proposal:
'002b-fraud-improved-recall.md' testing class weights.

This is the process working correctly — the gate caught an issue!"
```

[💻 Code: experiments/002-fraud-detection-classifier.md]
[📸 Screenshot: Confusion matrix and classification report]

---

#### 4.4 Choose Your Own Problem (Alternative Paths) (20 min)
**Content:**
- Not everyone needs to build the same models
- Alternative problems that teach the same concepts

> 🎯 **Choose Your Own Problem:** The regression and classification examples above teach the core patterns. If you'd prefer different problems that match your interests or domain, here are alternatives that work just as well:

**Alternative Regression Problems:**

| Problem | What You'll Learn | Ask ml-advisor |
|---------|-------------------|----------------|
| **House price prediction** | Feature scaling importance, handling outliers | "Help me set up a house price regression with location features" |
| **Energy consumption forecasting** | Time series features, cyclical patterns | "Create synthetic hourly energy data with daily/weekly patterns" |
| **Customer lifetime value** | Business metrics, long-tail distributions | "How do I predict CLV from purchase history?" |

**Alternative Classification Problems:**

| Problem | What You'll Learn | Ask ml-advisor |
|---------|-------------------|----------------|
| **Product recommendations** | Multi-class classification, cold start | "Help me build a product category classifier from purchase history" |
| **Customer churn** | Probability calibration, business actions | "What features predict customer churn?" |
| **Email/spam classification** | Text features, precision/recall trade-offs | "Create synthetic email data for spam detection" |
| **Loan approval** | Fairness considerations, explainability | "What should I consider for a loan approval classifier?" |

**Example Conversation — Switching Problems:**
```
Human: "Instead of fraud detection, I'd rather build a product 
recommendation model. Can I do that instead?"

ml-advisor: "Absolutely! Product recommendations teach the same 
classification concepts. Here's how to frame it:

**As a classification problem:**
- Input: Customer features + product features
- Output: Will this customer buy this product? (yes/no)
- Same metrics apply: precision, recall, F1

**Simpler approach for this course:**
- Predict product CATEGORY preference (multi-class)
- Features: Customer demographics, past purchase categories
- Output: Most likely next category (electronics, clothing, etc.)

**What you'll learn:**
- Multi-class classification (more than 2 outcomes)
- Softmax probabilities (confidence per category)
- Top-K accuracy (was the right answer in top 3 predictions?)

Want me to help create synthetic e-commerce data, or do you have 
purchase history from Course 2 we can adapt?"
```

> 💡 **Progressive Disclosure:** The specific problem matters less than the process. Pick what interests you — the experiment proposal → train → evaluate → review pattern works for any ML problem.

---

#### 4.5 The model-trainer Agent (20 min)
**Content:**
- Creating the training agent
- **Model tier: Balanced** — training involves judgment calls, not just execution
- Why the restriction "follow proposal exactly": Changes require new proposals
- Agent follows experiment proposals from 4.2 or 4.3

**Agent Definition Preview:**
```yaml
## Restrictions
- Must follow approved experiment proposal exactly
- Cannot change evaluation metrics or success criteria
- Cannot change hyperparameters without new proposal
- Must save model with version in filename
```

---

#### 4.6 scikit-learn Pipelines as Chunked Workflows (20 min)
**Content:**
- **Key insight:** An sklearn Pipeline IS spec-driven development
- Each step is: Named, Testable, Replaceable
- **The chunk-verify pattern:**
  - Chunk 1: Load features → Verify: features match schema
  - Chunk 2: Train model → Verify: cross-validation scores
  - Chunk 3: Save model → Verify: file exists, loadable

```python
from sklearn.pipeline import Pipeline

# This IS chunked workflow
model_pipeline = Pipeline([
    ('preprocessor', preprocessor),      # Chunk 1: Transform
    ('classifier', RandomForestClassifier())  # Chunk 2: Train
])

# Each step is:
# - Named (identifiable in errors)
# - Testable (can inspect intermediate output)
# - Replaceable (swap classifier without changing preprocessor)
```

[💻 Code: src/models/train.py]
[📊 Diagram: Training pipeline as flow chart with verification points]
[✅ Checkpoint: module-4-training]

---

## Module 5: Evaluation as the "R" in DARE — Enterprise Reality
**Duration:** ~1.25 hours | **Tag:** `module-5-evaluation`

> 🏢 **Module Focus:** This module is intentionally more conceptual after the hands-on intensity of Module 4. We provide templates and frameworks rather than step-by-step coding. The goal: understand WHY evaluation matters in enterprise settings.

### Learning Objectives
- Understand why evaluation gates matter in enterprise contexts
- Learn about model drift and why "ship and forget" doesn't work
- Configure the evaluator agent using provided templates
- Define retraining triggers as business decisions

### Lessons

#### 5.1 Why Evaluation Gates Matter — The Enterprise Perspective (20 min)
**Content:**
- **The enterprise reality:** There's no expectation of perfection

> 🏢 **Enterprise Context:** In production ML, perfection is impossible. What matters is:
> 1. **Knowing** how well your model performs (metrics)
> 2. **Detecting** when performance degrades (monitoring)
> 3. **Responding** appropriately when it does (retraining triggers)
> 
> An 80% accurate model with monitoring beats a 95% model that's ignored.

- DARE Model applied to ML:

| Letter | Principle | ML Application |
|--------|-----------|----------------|
| **D** | Deterministic First | Data validation, unit tests, schema checks |
| **A** | AI for Ambiguity | Feature engineering, model selection |
| **R** | Review at Boundaries | **Evaluation gates before deployment** |
| **E** | Escalate on Failure | **Retraining triggers, drift detection** |

- Why "R" (Review) matters:
  - Metrics require judgment (which metric matters most?)
  - Thresholds are business decisions
  - Trade-offs need human input
  
- Why "E" (Escalate) matters:
  - Models degrade over time — this is NORMAL
  - You need a plan BEFORE it happens
  - Escalation paths should be documented upfront

**The Evaluation Checkpoint Pattern:**
```
Train → [Evaluation Gate] → Pass? → Deploy
              ↓                        ↓
           Fail?              [Monitor in Production]
              ↓                        ↓
         Escalate              Drift detected?
              ↓                        ↓
      New Experiment              Retrain
```

[📊 Diagram: Full evaluation lifecycle with monitoring loop]

**Key Insight:**
> "The evaluation gate isn't asking 'Is this model perfect?' It's asking 'Is this model good enough to deploy, and do we have a plan for when it degrades?'"

---

#### 5.2 Model Drift — The Reality of Production ML (20 min)
**Content:**
- **Why models degrade:** The world changes, but your model doesn't

> 🏢 **Enterprise Context:** In regulated industries like finance and healthcare, you must demonstrate that models are regularly evaluated and that there's a process for handling degradation. Your experiment proposals and evaluation logs ARE your audit trail.

**Types of Drift:**

| Drift Type | What Changes | Example | Detection |
|------------|--------------|---------|-----------|
| **Data Drift** | Input distribution | Customer demographics shift | Compare feature distributions |
| **Concept Drift** | Relationship between inputs and outputs | What "fraud" looks like changes | Monitor prediction accuracy |
| **Label Drift** | Target distribution | Fraud rate increases from 2% to 5% | Track target ratios |

**Real-World Examples:**

```
📉 Data Drift Example:
Your model was trained on 2019-2022 data.
In 2023, a new competitor launched.
Customer behavior changed — but your model doesn't know.
Result: Predictions based on outdated patterns.

📉 Concept Drift Example:
Your fraud model learned that "international transactions" = higher risk.
Your company expanded internationally — legitimate international transactions increased.
The old pattern no longer applies.
Result: Too many false positives on legitimate international purchases.

📉 Label Drift Example:
Economic recession hits.
Fraud rate jumps from 2% to 8%.
Your model's threshold was calibrated for 2% fraud.
Result: Missing fraud because the baseline changed.
```

**Detection Strategies:**

| Strategy | Complexity | What It Catches |
|----------|------------|-----------------|
| **Scheduled evaluation** | Low | Gradual degradation |
| **Statistical tests on inputs** | Medium | Data drift |
| **Performance monitoring** | Medium | Concept drift (if you have labels) |
| **Prediction distribution monitoring** | Medium | Model behavior changes |

**Simple Monitoring Template:**
```python
# src/monitoring/drift_detection.py
"""
Minimal drift detection — customize for your needs.
"""

def check_feature_drift(current_data, baseline_stats, threshold=0.1):
    """
    Compare current feature distributions to training baseline.
    
    Returns dict of features with significant drift.
    """
    drift_report = {}
    
    for feature in baseline_stats.keys():
        baseline_mean = baseline_stats[feature]['mean']
        baseline_std = baseline_stats[feature]['std']
        current_mean = current_data[feature].mean()
        
        # Simple z-score check
        z_score = abs(current_mean - baseline_mean) / baseline_std
        
        if z_score > threshold:
            drift_report[feature] = {
                'baseline_mean': baseline_mean,
                'current_mean': current_mean,
                'z_score': z_score,
                'status': '⚠️ DRIFT DETECTED'
            }
    
    return drift_report

def check_prediction_drift(recent_predictions, baseline_distribution):
    """
    Check if prediction distribution has shifted.
    
    For classification: Compare class ratios
    For regression: Compare mean/std of predictions
    """
    # Implementation depends on your model type
    pass
```

> 💡 **Progressive Disclosure:** This is a starting point. When you need production-grade monitoring, look at tools like Evidently, WhyLabs, or AWS SageMaker Model Monitor. The concepts are the same.

[📊 Diagram: Types of model drift with visual examples]

---

#### 5.3 The evaluator Agent — Templates & Configuration (20 min)
**Content:**
- The evaluator agent is a GATE — read-only, cannot modify what it evaluates
- **We provide templates** — customize for your use case

> 📝 **Template Approach:** After the hands-on Module 4, this module provides ready-to-use templates. Customize them; don't build from scratch.

**evaluator Agent Template:**
```yaml
# skills/evaluatorSKILL.md
---
name: evaluator
description: Read-only model evaluation against success criteria
tools:
  - read
  - search
  - terminal  # For running evaluation scripts only
model_tier: fast
---

## Role
You evaluate models against experiment success criteria.
You do NOT modify models or training code.

## Capabilities
- Run evaluation scripts (`make evaluate`)
- Compare results to success criteria from experiment proposal
- Generate pass/fail reports
- Flag failures for escalation

## Restrictions
- Read-only — cannot modify model or training code
- Cannot change success criteria (requires new proposal)
- Must reference experiment proposal for thresholds

## Evaluation Workflow

1. **Load context**
   - Read the experiment proposal for success criteria
   - Check HISTORY.md for any relevant prior decisions

2. **Run evaluation**
   ```bash
   make evaluate MODEL=models/[version].pkl EXPERIMENT=experiments/[number].md
   ```

3. **Generate report**
   Use the Evaluation Report Template (see below)

4. **Determine outcome**
   - ALL criteria pass → Approve for deployment
   - ANY criteria fail → Escalate with specific failures

## Evaluation Report Template

```markdown
# Evaluation Report: [Experiment Name]

**Model:** [model filename]
**Date:** [timestamp]
**Evaluator:** evaluator agent

## Results Summary

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| [metric1] | [threshold] | [value] | ✅ Pass / ❌ Fail |
| [metric2] | [threshold] | [value] | ✅ Pass / ❌ Fail |

## Overall Status: [PASSED / FAILED]

## Details
[Any additional observations, warnings, or recommendations]

## Next Steps
- If PASSED: Ready for deployment review
- If FAILED: [Specific guidance on what to address]
```

## Handoffs
- Receives from: model-trainer (model ready)
- Hands off to: reviewer (if pass), human (if fail)
```

**Evaluation Script Template:**
```python
# src/evaluation/evaluate.py
"""
Model evaluation script — run via `make evaluate`

Usage:
    python src/evaluation/evaluate.py \
        --model models/baseline_v1.pkl \
        --experiment experiments/001-baseline.md \
        --test-data data/features/test.csv
"""

import argparse
import json
import yaml
from pathlib import Path
from datetime import datetime

import joblib
import pandas as pd
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    mean_squared_error, r2_score, mean_absolute_error
)

def load_experiment_criteria(experiment_path):
    """Extract success criteria from experiment proposal."""
    # Parse the markdown to find the Success Criteria section
    # Returns dict like: {'accuracy': 0.7, 'recall': 0.6}
    # Implementation: read file, find table, parse values
    pass

def evaluate_classifier(model, X_test, y_test):
    """Calculate classification metrics."""
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1] if hasattr(model, 'predict_proba') else None
    
    return {
        'accuracy': accuracy_score(y_test, y_pred),
        'precision': precision_score(y_test, y_pred, zero_division=0),
        'recall': recall_score(y_test, y_pred, zero_division=0),
        'f1': f1_score(y_test, y_pred, zero_division=0),
    }

def evaluate_regressor(model, X_test, y_test):
    """Calculate regression metrics."""
    y_pred = model.predict(X_test)
    
    return {
        'rmse': mean_squared_error(y_test, y_pred, squared=False),
        'mae': mean_absolute_error(y_test, y_pred),
        'r2': r2_score(y_test, y_pred),
    }

def check_against_criteria(results, criteria):
    """Compare results to success criteria."""
    status = {}
    
    for metric, threshold in criteria.items():
        actual = results.get(metric)
        if actual is None:
            status[metric] = {'threshold': threshold, 'actual': 'N/A', 'pass': False}
            continue
            
        # For most metrics, higher is better
        # Exception: RMSE, MAE — lower is better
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

def generate_report(model_path, experiment_path, status):
    """Generate markdown evaluation report."""
    all_passed = all(s['pass'] for s in status.values())
    
    report = f"""# Evaluation Report

**Model:** {model_path}
**Experiment:** {experiment_path}
**Timestamp:** {datetime.now().isoformat()}

## Results

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
"""
    
    for metric, data in status.items():
        icon = "✅" if data['pass'] else "❌"
        report += f"| {metric} | {data['threshold']} | {data['actual']} | {icon} |\n"
    
    report += f"\n## Overall: {'✅ PASSED' if all_passed else '❌ FAILED'}\n"
    
    if not all_passed:
        report += "\n## Failed Criteria\n"
        for metric, data in status.items():
            if not data['pass']:
                report += f"- **{metric}**: Got {data['actual']}, needed {data['threshold']}\n"
    
    return report, all_passed

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--model', required=True)
    parser.add_argument('--experiment', required=True)
    parser.add_argument('--test-data', required=True)
    parser.add_argument('--output', default='evaluation_report.md')
    args = parser.parse_args()
    
    # Load everything
    model = joblib.load(args.model)
    test_df = pd.read_csv(args.test_data)
    criteria = load_experiment_criteria(args.experiment)
    
    # Determine model type and evaluate
    # (You'd detect this from the model or experiment proposal)
    X_test = test_df.drop('target', axis=1)
    y_test = test_df['target']
    
    results = evaluate_classifier(model, X_test, y_test)  # or evaluate_regressor
    status = check_against_criteria(results, criteria)
    report, passed = generate_report(args.model, args.experiment, status)
    
    # Output
    print(report)
    Path(args.output).write_text(report)
    
    # Exit code for CI/CD integration
    exit(0 if passed else 1)

if __name__ == '__main__':
    main()
```

**Prompt Template — Using evaluator Agent:**
```
I've finished training my model. Please evaluate it:

Model: models/fraud_classifier_v1.pkl
Experiment: experiments/002-fraud-detection-classifier.md
Test data: data/features/test.csv

Run the evaluation and generate a report. If any criteria fail, 
explain what I should do next.
```

[💻 Code: evaluatorSKILL.md template]
[💻 Code: src/evaluation/evaluate.py template]

---

#### 5.4 Retraining Triggers — Business Decisions, Not Technical Ones (25 min)
**Content:**
- **Retraining triggers are business decisions** — not just technical thresholds

> 🏢 **Enterprise Context:** "When should we retrain?" is a business question disguised as a technical one. It involves:
> - Cost of retraining (compute, engineering time)
> - Cost of degraded performance (lost revenue, compliance risk)
> - Organizational readiness (who approves? who deploys?)

**Retraining Trigger Framework:**

| Trigger Type | When to Use | Example |
|--------------|-------------|---------|
| **Scheduled** | Stable environments, compliance requirements | "Retrain quarterly regardless of performance" |
| **Threshold-based** | When you have ground truth labels | "Retrain when accuracy drops below 70%" |
| **Event-based** | Known business changes | "Retrain after product launch" |
| **Drift-based** | When monitoring detects shifts | "Retrain when feature drift score > 2.0" |

**Decision Flowchart:**

```
┌─────────────────────────────────────────────────────────────┐
│                 RETRAINING DECISION FLOW                     │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────────┐                                       │
│  │ Scheduled review │                                       │
│  │ (monthly/quarterly)                                      │
│  └────────┬─────────┘                                       │
│           ▼                                                  │
│  ┌──────────────────┐     No      ┌─────────────────────┐  │
│  │ Performance      │─────────────►│ Document & continue │  │
│  │ degraded?        │             │ monitoring          │  │
│  └────────┬─────────┘             └─────────────────────┘  │
│           │ Yes                                              │
│           ▼                                                  │
│  ┌──────────────────┐     No      ┌─────────────────────┐  │
│  │ Below critical   │─────────────►│ Schedule retraining │  │
│  │ threshold?       │             │ for next sprint     │  │
│  └────────┬─────────┘             └─────────────────────┘  │
│           │ Yes                                              │
│           ▼                                                  │
│  ┌──────────────────┐                                       │
│  │ ESCALATE:        │                                       │
│  │ Immediate action │                                       │
│  │ required         │                                       │
│  └──────────────────┘                                       │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

**Retraining Trigger Template (add to experiment proposal):**

```markdown
## Retraining Triggers

### Scheduled Review
- **Frequency:** Monthly performance review
- **Owner:** ML team
- **Process:** Run evaluation suite, document results

### Threshold Triggers
| Metric | Warning | Critical | Action |
|--------|---------|----------|--------|
| Accuracy | < 72% | < 65% | Warning: schedule retrain. Critical: immediate escalation |
| Recall | < 55% | < 45% | Warning: investigate. Critical: immediate escalation |

### Event Triggers
- [ ] Major product launch
- [ ] Significant market change
- [ ] Data source changes
- [ ] Regulatory requirement changes

### Escalation Path
1. **Warning level:** ML team investigates, schedules retraining
2. **Critical level:** Notify stakeholders, consider model rollback
3. **Emergency:** Fallback to rule-based system while retraining

### Rollback Plan
- Previous model version: models/fraud_classifier_v0.pkl
- Rollback command: `make rollback MODEL=v0`
- Notification: Alert #ml-alerts channel
```

**Example Conversation — Defining Triggers:**
```
Human: "How do I decide when to retrain my fraud model?"

ml-advisor: "Great question! Let's think through the business context:

**Questions to answer:**

1. **What's the cost of degraded performance?**
   - Missing 10% more fraud = $X per month
   - False positives = customer complaints
   - Compliance risk?

2. **What's the cost of retraining?**
   - Engineering time: ~4 hours?
   - Compute: ~$20?
   - Deployment risk: Low (you have rollback)

3. **How quickly does fraud evolve?**
   - Fraud patterns change fast
   - Suggests more frequent monitoring

**My recommendation for fraud detection:**

| Trigger | Threshold | Rationale |
|---------|-----------|-----------|
| Scheduled | Monthly review | Fraud evolves quickly |
| Recall | < 55% warning, < 45% critical | Business can't tolerate missing fraud |
| Precision | < 50% warning | Too many false alarms = customer churn |
| Event | After fraud ring detected | Known pattern change |

**Add this to your experiment proposal** so future you (or your team) 
knows exactly when to act.

Want me to help draft the retraining trigger section?"
```

> 💡 **Progressive Disclosure:** This framework scales. For a simple project, scheduled quarterly review is fine. For high-stakes production, you'd add automated alerting. Start simple, add complexity when needed.

[📊 Diagram: Retraining decision flowchart]
[💻 Code: Retraining trigger template]
[✅ Checkpoint: module-5-evaluation]

---

