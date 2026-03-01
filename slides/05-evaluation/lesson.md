# Module 5: Evaluation as Enterprise Reality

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

