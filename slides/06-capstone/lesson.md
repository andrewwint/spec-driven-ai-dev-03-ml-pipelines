# Module 6: Model Selection & Connecting Forward

## Module 6: Model Selection & Connecting Forward — Strategic Wrap-Up
**Duration:** ~1.25 hours | **Tag:** `module-6-complete`

> 🏢 **Module Focus:** This final module is strategic and conceptual. You've done the hands-on work — now we ensure you have everything documented for Course 4 handoff and future maintenance.

### Learning Objectives
- Apply ROI trade-off analysis to model selection (same pattern as Course 2)
- Document your work for handoff to Course 4 (API integration)
- Complete the ML pipeline with proper documentation

### Lessons

#### 6.1 Model Selection as ROI Trade-off Analysis (25 min)
**Content:**
- **Same pattern as Course 2 deployment decisions**

| Course 2 Decision | Course 3 Decision |
|-------------------|-------------------|
| "Lambda vs. ECS for this workload?" | "Random Forest vs. XGBoost for this problem?" |
| Factors: cost, scale, complexity | Factors: accuracy, latency, interpretability |
| Trade-off documented in proposal | Trade-off documented in experiment |

> 🏢 **Enterprise Context:** Model selection isn't just about accuracy. In enterprise settings, you're balancing:
> - **Performance:** How accurate is it?
> - **Latency:** How fast for real-time predictions?
> - **Interpretability:** Can you explain predictions to regulators/customers?
> - **Maintainability:** Can your team support it?
> - **Cost:** Training and inference costs at scale?

**Model Selection Decision Matrix Template:**

```markdown
# experiments/003-model-selection.md

## Question
Which model best balances our requirements for production deployment?

## Candidates Evaluated

| Model | Accuracy | Latency (p95) | Interpretability | Training Time | Complexity |
|-------|----------|---------------|------------------|---------------|------------|
| Logistic Regression | 71% | 5ms | High | 10 sec | Low |
| Random Forest | 76% | 50ms | Medium | 2 min | Medium |
| XGBoost | 78% | 60ms | Low | 5 min | High |

## Trade-off Analysis

### Performance vs. Interpretability
- XGBoost wins on accuracy (+7% over LR)
- But: Can we explain predictions? Required for [compliance/customer trust/debugging]
- Verdict: [Your decision based on business context]

### Latency Requirements
- API SLA: 200ms end-to-end
- Model latency budget: ~100ms
- All candidates meet this requirement
- Verdict: Latency not a differentiator

### Maintenance Burden
- Team ML experience: [Junior/Mid/Senior]
- Logistic Regression: Anyone can debug
- XGBoost: Needs ML expertise to tune
- Verdict: [Your decision based on team]

### Cost at Scale
- Daily predictions: 100,000
- Logistic Regression: ~$0.50/day compute
- XGBoost: ~$2.00/day compute
- Verdict: [Significant or negligible difference?]

## Decision

**Selected model:** [Your choice]

**Rationale:** [2-3 sentences explaining the key factors]

**Trade-offs accepted:**
- [What are you giving up by not choosing the alternatives?]

**Review date:** [When will you revisit this decision?]
```

**Example Conversation — ROI Trade-off:**
```
Human: "I have three models that all pass the evaluation gate. 
How do I choose which one to deploy?"

ml-advisor: "Great problem to have! Let's build a decision matrix.
I'll ask some questions to guide the analysis:

**Question 1: What's the accuracy difference worth?**
- Logistic Regression: 71%
- Random Forest: 76%  
- XGBoost: 78%

The gap is 7 percentage points. On 10,000 daily predictions:
- LR: 2,900 errors
- XGBoost: 2,200 errors
- Difference: 700 predictions/day

Is fixing 700 more predictions worth the added complexity?
What's the cost of a wrong prediction in your domain?

**Question 2: Who maintains this?**
- If your team is new to ML: Logistic Regression
- If you have ML engineers: Any option works
- If you're handing off to another team: Document everything

**Question 3: What's your latency budget?**
- Real-time API with 100ms budget: Consider LR or RF
- Batch predictions overnight: Latency doesn't matter
- What's your use case?

**Question 4: Do you need to explain predictions?**
- Regulated industry: Interpretability matters
- Internal tool: Less important
- Customer-facing: 'Why was I flagged?' 

Based on your answers, I can help you complete the decision matrix."
```

> 💡 **Progressive Disclosure:** The full trade-off analysis lives in the experiment file. AGENTS.md just says "for model selection decisions, see experiments/003-*.md"

[📊 Diagram: Model selection decision matrix]
[💻 Code: experiments/003-model-selection.md template]

---

#### 6.2 Documentation for Handoff — What Future You Needs (20 min)
**Content:**
- Documentation isn't bureaucracy — it's a gift to future you (and your team)

> 🏢 **Enterprise Context:** In enterprise settings, the person who deploys the model is often NOT the person who trained it. Your documentation is the bridge.

**Handoff Documentation Checklist:**

```markdown
# Model Handoff Checklist

## For Course 4 (API Integration)

### Artifacts
- [ ] Trained model file: `models/[name]_v[version].pkl`
- [ ] Prediction function: `src/models/predict.py`
- [ ] Feature schema: `docs/feature_schema.yaml`
- [ ] API contract: `docs/api-contract.yaml`

### Documentation
- [ ] Model card completed (see template below)
- [ ] Experiment proposal with results
- [ ] Evaluation report
- [ ] Retraining triggers defined

### Verification
- [ ] `make test` passes
- [ ] `make evaluate` passes
- [ ] Model loads successfully
- [ ] Prediction function returns expected format

## Model Card Template

```markdown
# Model Card: [Model Name]

## Overview
- **Purpose:** [What does this model predict?]
- **Version:** [e.g., v1.0]
- **Training date:** [When was it trained?]
- **Owner:** [Who maintains this?]

## Performance
- **Primary metric:** [e.g., F1 = 0.73]
- **Evaluation date:** [When was it last evaluated?]
- **Test set:** [Description of evaluation data]

## Intended Use
- **Primary use case:** [e.g., Real-time fraud scoring via API]
- **Users:** [e.g., Transaction processing system]
- **Out of scope:** [What should this NOT be used for?]

## Inputs
- **Features required:** [List with types and ranges]
- **Example input:** [JSON example]

## Outputs
- **Prediction format:** [e.g., {"prediction": 0/1, "probability": 0.0-1.0}]
- **Example output:** [JSON example]

## Limitations
- **Known limitations:** [e.g., "Trained on US transactions only"]
- **Failure modes:** [When might this model fail?]
- **Bias considerations:** [Any known biases?]

## Maintenance
- **Retraining triggers:** [Link to experiment proposal]
- **Monitoring:** [What metrics to watch]
- **Escalation:** [Who to contact if issues]
```

**HISTORY.md Final Entry Template:**
```markdown
## [Date] — Model Ready for API Integration

### Summary
Completed ML pipeline for [problem]. Model ready for Course 4 integration.

### Artifacts Delivered
| Artifact | Location | Verified |
|----------|----------|----------|
| Trained model | models/fraud_classifier_v1.pkl | ✅ |
| Prediction function | src/models/predict.py | ✅ |
| API contract | docs/api-contract.yaml | ✅ |
| Model card | docs/model-card.md | ✅ |

### Key Decisions (For Future Reference)
1. **Model choice:** Random Forest over XGBoost
   - Rationale: Better interpretability for compliance
   - Trade-off: Accepted 2% lower accuracy
   - See: experiments/003-model-selection.md

2. **Threshold:** 0.5 probability threshold for classification
   - Rationale: Balanced precision/recall
   - See: experiments/002-fraud-detection.md

3. **Retraining:** Monthly scheduled review
   - Triggers defined in experiment proposal
   - Owner: ML team

### Open Items for Course 4
- [ ] API endpoint design
- [ ] Authentication/authorization
- [ ] Rate limiting strategy
- [ ] Monitoring integration
```

---

#### 6.3 Connecting to Course 4 — The Handoff (20 min)
**Content:**
- What Course 4 receives from this course

**Handoff Package:**

| Artifact | Location | Purpose |
|----------|----------|---------|
| Trained model | `models/[name]_v1.pkl` | Load for predictions |
| Prediction function | `src/models/predict.py` | Wrap in API endpoint |
| Feature schema | `docs/feature_schema.yaml` | Validate API inputs |
| API contract | `docs/api-contract.yaml` | Define endpoint interface |
| Model card | `docs/model-card.md` | Document model for API consumers |
| Evaluation metrics | `experiments/*.md` | Document API accuracy |

**API Contract Template:**
```yaml
# docs/api-contract.yaml
# This is what Course 4's api-advisor will read

openapi: 3.0.0
info:
  title: Fraud Detection API
  version: 1.0.0
  description: |
    Real-time fraud scoring for transactions.
    Model: fraud_classifier_v1
    Last evaluated: [date]
    Performance: F1 = 0.73, Recall = 0.68

paths:
  /predict:
    post:
      summary: Score a transaction for fraud
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/PredictionRequest'
      responses:
        '200':
          description: Prediction result
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PredictionResponse'

components:
  schemas:
    PredictionRequest:
      type: object
      required:
        - amount
        - merchant_category
        - hour
        - is_international
      properties:
        amount:
          type: number
          description: Transaction amount in USD
          minimum: 0
          example: 150.00
        merchant_category:
          type: string
          enum: [retail, dining, travel, entertainment, other]
          example: retail
        hour:
          type: integer
          minimum: 0
          maximum: 23
          description: Hour of transaction (24-hour format)
          example: 14
        is_international:
          type: boolean
          description: Whether transaction is international
          example: false
    
    PredictionResponse:
      type: object
      properties:
        prediction:
          type: integer
          enum: [0, 1]
          description: 0 = legitimate, 1 = fraud
        probability:
          type: number
          minimum: 0
          maximum: 1
          description: Probability of fraud
        model_version:
          type: string
          description: Model version used for prediction
        request_id:
          type: string
          description: Unique request identifier for tracking
```

**Prediction Function Template:**
```python
# src/models/predict.py
"""
Prediction interface for API integration.
Course 4 wraps this in Flask endpoint.
"""

import joblib
import numpy as np
from pathlib import Path
from typing import Dict, Any

class FraudPredictor:
    """
    Production prediction interface.
    
    Usage:
        predictor = FraudPredictor()
        result = predictor.predict({
            'amount': 150.00,
            'merchant_category': 'retail',
            'hour': 14,
            'is_international': False
        })
    """
    
    def __init__(self, model_path: str = 'models/fraud_classifier_v1.pkl'):
        self.model = joblib.load(model_path)
        self.model_version = Path(model_path).stem
        self.feature_order = ['amount', 'merchant_category', 'hour', 'is_international']
        self.category_encoding = {
            'retail': 0, 'dining': 1, 'travel': 2, 
            'entertainment': 3, 'other': 4
        }
    
    def predict(self, features: Dict[str, Any]) -> Dict[str, Any]:
        """
        Make single prediction.
        
        Args:
            features: Dict matching API contract schema
        
        Returns:
            Prediction result with probability and metadata
        
        Raises:
            ValueError: If required features missing or invalid
        """
        # Validate required features
        self._validate_input(features)
        
        # Prepare feature vector
        X = self._prepare_features(features)
        
        # Make prediction
        prediction = int(self.model.predict(X)[0])
        probability = float(self.model.predict_proba(X)[0][1])
        
        return {
            'prediction': prediction,
            'probability': round(probability, 4),
            'model_version': self.model_version
        }
    
    def _validate_input(self, features: Dict[str, Any]) -> None:
        """Validate input features against schema."""
        required = ['amount', 'merchant_category', 'hour', 'is_international']
        missing = [f for f in required if f not in features]
        if missing:
            raise ValueError(f"Missing required features: {missing}")
        
        if features['amount'] < 0:
            raise ValueError("Amount must be non-negative")
        
        if features['merchant_category'] not in self.category_encoding:
            raise ValueError(f"Invalid merchant_category: {features['merchant_category']}")
        
        if not 0 <= features['hour'] <= 23:
            raise ValueError("Hour must be 0-23")
    
    def _prepare_features(self, features: Dict[str, Any]) -> np.ndarray:
        """Transform features to model input format."""
        X = np.array([[
            features['amount'],
            self.category_encoding[features['merchant_category']],
            features['hour'],
            int(features['is_international'])
        ]])
        return X


# Convenience function for simple usage
def predict(features: Dict[str, Any], model_path: str = None) -> Dict[str, Any]:
    """
    Stateless prediction function.
    
    For high-throughput, use FraudPredictor class to avoid
    reloading model on each call.
    """
    predictor = FraudPredictor(model_path) if model_path else FraudPredictor()
    return predictor.predict(features)
```

> 💡 **Progressive Disclosure for Course 4:** The API contract file IS progressive disclosure. Course 4's api-advisor reads this file when building the endpoint — we don't dump all API details now.

[💻 Code: docs/api-contract.yaml]
[💻 Code: src/models/predict.py]

---

#### 6.4 Course Capstone — Final Verification (20 min)
**Content:**
- Light hands-on: Run the verification checklist

**Final Verification Checklist:**
```bash
# 1. All tests pass
make test
# Expected: All green

# 2. Evaluation passes
make evaluate MODEL=models/fraud_classifier_v1.pkl
# Expected: All criteria pass

# 3. Model loads and predicts
python -c "
from src.models.predict import FraudPredictor
p = FraudPredictor()
result = p.predict({
    'amount': 150.0,
    'merchant_category': 'retail',
    'hour': 14,
    'is_international': False
})
print(result)
"
# Expected: {'prediction': 0, 'probability': 0.23, 'model_version': 'fraud_classifier_v1'}

# 4. Documentation complete
ls docs/
# Expected: api-contract.yaml, model-card.md, feature_schema.yaml
```

**Final Project Structure:**
```
ml-pipeline/
├── README.md
├── CHANGELOG.md
├── HISTORY.md                      # Full project memory
├── AGENTS.md                       # Team documentation
├── Makefile
├── .pre-commit-config.yaml
├── requirements.txt
├── notebooks/
│   ├── 01-data-analysis.ipynb
│   ├── 02-feature-engineering.ipynb
│   ├── 03-model-training.ipynb
│   └── 04-evaluation.ipynb
├── src/
│   ├── data/
│   │   └── synthetic.py            # Synthetic data generators
│   ├── features/
│   │   └── build_features.py
│   ├── models/
│   │   ├── train.py
│   │   └── predict.py              # For Course 4
│   ├── evaluation/
│   │   └── evaluate.py
│   └── monitoring/
│       └── drift_detection.py
├── experiments/
│   ├── 001-seasonal-sales-regression.md
│   ├── 002-fraud-detection-classifier.md
│   └── 003-model-selection.md
├── models/
│   ├── sales_regression_v1.pkl
│   └── fraud_classifier_v1.pkl
├── data/
│   ├── raw/
│   ├── processed/
│   └── features/
├── docs/
│   ├── api-contract.yaml           # For Course 4
│   ├── model-card.md
│   ├── feature_schema.yaml
│   └── patterns/
│       └── feature-patterns.md
├── tests/
│   ├── test_features.py
│   └── test_evaluation.py
└── .github/
    └── agents/
        ├── ml-advisorSKILL.md
        ├── feature-engineerSKILL.md
        ├── model-trainerSKILL.md
        ├── evaluatorSKILL.md
        └── reviewerSKILL.md
```

[📸 Screenshot: Final project structure in VS Code]
[📸 Screenshot: make test and make evaluate passing]
[✅ Checkpoint: module-6-complete]

---

# Development Prompts

Use these prompts to create the course artifacts.

## Prompt: Create Experiment Proposal Template

```
Help me create the experiment proposal template (experiments/001-seasonal-sales-regression.md).

This is the ML version of Course 2's focused proposals. It should include:
1. Hypothesis section (what we're testing)
2. Data requirements (what features, how much data)
3. Success criteria (metrics, thresholds with rationale)
4. Approach (specific model, hyperparameters)
5. Retraining triggers section (when to retrain)
6. Rollback plan (what if it doesn't work)
7. Resource estimates (training time, compute)
8. "Not included" section (prevents scope creep)

Apply the "one thing at a time" principle from Course 2.
Use seasonal sales prediction as the example.
```

---

## Prompt: Create ml-advisor with Progressive Disclosure

```
Help me create the ml-advisorSKILL.md file that demonstrates progressive disclosure.

It should mirror the data-advisor pattern from Course 2:
1. Minimal upfront instructions (just role + tools)
2. A "Progressive Disclosure Hints" section with specific hints:
   - Feature engineering → read docs/patterns/feature-patterns.md
   - Model evaluation → check experiments/ folder for prior results
   - Hyperparameter tuning → check existing experiments for conventions
   - Synthetic data → explain how to generate when asked
   - Model drift → explain concepts and point to monitoring templates
3. Handoffs to feature-engineer and model-trainer
4. Teaching approach (WHY before HOW, analogies, pitfalls)
5. Example conversation patterns for common questions
```

---

## Prompt: Create Model Selection Lesson (ROI Pattern)

```
Help me create the Model Selection lesson that mirrors Course 2's deployment decision lesson.

This uses the same ROI trade-off analysis pattern:
- Multiple options with honest trade-offs
- Decision matrix comparing algorithms (accuracy, latency, interpretability, maintenance)
- "Don't over-engineer" check (don't use neural nets when logistic regression works)
- Questions to help decide based on business context
- Document the rationale in experiment proposal

Include enterprise context:
- Compliance requirements
- Team capabilities
- Maintenance burden
- Total cost of ownership

Show sample conversations with ml-advisor exploring options.
```

---

## Prompt: Create evaluator Agent

```
Help me create the evaluatorSKILL.md file.

This is a GATE agent (read-only, cannot modify model). It should:
- Run evaluation metrics from experiment proposal
- Compare against success criteria
- Generate pass/fail report with details
- Approve or reject model promotion
- Escalate issues to human reviewer
- Report findings in structured format
- Reference the experiment proposal for context

Include:
- Evaluation report template
- Pass/fail determination logic
- Escalation guidance

This should be template-focused (Module 5 is conceptual).
```

---

## Prompt: Create Model Drift Explanation

```
Help me create content explaining model drift for developers who may be new to ML.

Cover:
1. What is model drift? (concept explanation)
2. Types of drift (data drift, concept drift, label drift)
3. Real-world examples that make it concrete
4. Simple detection strategies
5. When to worry vs. when it's normal

Use analogies that developers will understand.
Keep it conceptual — this is for Module 5 which is less hands-on.
```

---

## Prompt: Create Retraining Triggers Framework

```
Help me create a framework for defining retraining triggers.

This should be business-focused, not just technical:
1. Types of triggers (scheduled, threshold, event, drift)
2. Decision factors (cost of degradation vs. cost of retraining)
3. Escalation paths
4. Template for documenting triggers in experiment proposals

Include:
- Decision flowchart
- Example conversation with ml-advisor
- Template sections to add to experiment proposals

Enterprise context: Different organizations have different risk tolerances.
```

---

## Prompt: Create Synthetic Data Examples

```
Help me create examples of synthetic data generation that ml-advisor can reference.

Include examples for:
1. Seasonal sales data (regression) - monthly data with trends and seasonality
2. Fraud detection data (classification) - imbalanced transaction data
3. E-commerce purchases (classification) - customer/product interactions
4. Customer churn (classification) - subscription/usage patterns

Each example should:
- Use pandas and numpy (no special libraries needed)
- Include realistic feature names
- Add appropriate noise/randomness
- Be reproducible (random_state)
- Include comments explaining the patterns being created
```

---

# Key Artifacts to Create

## Agent Definitions

| File | Type | Priority | Notes |
|------|------|----------|-------|
| `skills/ml-advisorSKILL.md` | Advisor | Module 2 | Include progressive disclosure hints |
| `skills/feature-engineerSKILL.md` | Doer | Module 3 | |
| `skills/model-trainerSKILL.md` | Doer | Module 4 | |
| `skills/evaluatorSKILL.md` | Gate | Module 5 | Template-focused |
| `skills/reviewerSKILL.md` | Gate | Module 6 | |

## Experiment Proposals

| File | Purpose | Module |
|------|---------|--------|
| `experiments/TEMPLATE-experiment-proposal.md` | Template for all experiments | Module 2 |
| `experiments/001-seasonal-sales-regression.md` | Sales prediction baseline | Module 4 |
| `experiments/002-fraud-detection-classifier.md` | Fraud detection with imbalance handling | Module 4 |
| `experiments/003-model-selection.md` | ROI trade-off analysis | Module 6 |

## Source Code (Templates)

| File | Purpose | Module |
|------|---------|--------|
| `src/features/build_features.py` | Feature pipeline | Module 3 |
| `src/models/train.py` | Training script | Module 4 |
| `src/models/predict.py` | Prediction interface for API | Module 6 |
| `src/evaluation/evaluate.py` | Evaluation pipeline | Module 5 |
| `src/monitoring/drift_detection.py` | Drift detection template | Module 5 |
| `src/data/synthetic.py` | Synthetic data generators | Module 1/4 |

## Documentation

| File | Purpose | Module |
|------|---------|--------|
| `AGENTS.md` | Agent team documentation | Module 1 |
| `HISTORY.md` | Project memory | Throughout |
| `docs/api-contract.yaml` | API schema for Course 4 | Module 6 |
| `docs/model-card.md` | Model documentation | Module 6 |
| `docs/feature_schema.yaml` | Feature documentation | Module 6 |
| `docs/patterns/feature-patterns.md` | Feature engineering reference | Module 3 |

---

# File Generation Guidelines

## skill file Format

All agent files follow this YAML frontmatter + markdown structure:

```markdown
---
name: [agent-name]
description: [one-line description]
tools:
  - read
  - edit        # only if Doer
  - terminal    # if needed
model_tier: [fast|balanced]
handoffs:
  - label: [Button Label]
    agent: [target-agent]
---

# [Agent Name] Agent

[Role description paragraph]

## Role
[What this agent is responsible for]

## Capabilities
[What tools it can use]

## Restrictions
[What it cannot do]

## Rules
- ❌ CANNOT [restriction]
- ✅ CAN [capability]
- ✅ MUST [requirement]

## Handoffs
- Receives from: [which agents]
- Hands off to: [which agents]
```

---

## Experiment Proposal Format

All experiment proposals follow this structure with the **Retraining Triggers** section:

```markdown
# Experiment: [Name]

**Date:** [YYYY-MM-DD]
**Author:** [Name]
**Status:** [ ] Proposed → [ ] Approved → [ ] Running → [ ] Complete

## Hypothesis
[What we're testing — one hypothesis at a time]

> "If we [do X], then [Y will happen], because [reasoning]."

## Data Requirements

| Requirement | Value |
|-------------|-------|
| Dataset | [name/source] |
| Size | [rows] |
| Features | [list] |
| Target | [column] |
| Train/Test Split | [ratio, stratified?] |

## Success Criteria

| Metric | Threshold | Rationale |
|--------|-----------|-----------|
| [metric1] | > X | [why this threshold] |
| [metric2] | > Y | [why this threshold] |

**Primary metric:** [which one matters most]

## Approach

### Model
- **Algorithm:** [e.g., RandomForestClassifier]
- **Hyperparameters:** [key params]

### Validation
- **Method:** [e.g., 5-fold cross-validation]
- **Holdout:** [test set size]

## Retraining Triggers

### Scheduled Review
- **Frequency:** [Monthly/Quarterly]
- **Owner:** [Team/Role]

### Threshold Triggers
| Metric | Warning | Critical | Action |
|--------|---------|----------|--------|
| [metric] | < X% | < Y% | [action] |

### Event Triggers
- [ ] Major product launch
- [ ] Data source changes
- [ ] Regulatory changes

### Escalation Path
1. Warning: [action]
2. Critical: [action]
3. Emergency: [fallback]

## Rollback Plan
- **Previous model:** [path or version]
- **Fallback:** [alternative approach]

## Resource Estimates

| Resource | Estimate |
|----------|----------|
| Training time | [minutes/hours] |
| Compute cost | [$ or tier] |

## Not Included

> Prevents scope creep. List what this experiment will NOT do.

- [ ] [Thing we're not doing]
- [ ] [Another thing]

## Results

> Fill in after experiment completes.

### Metrics Achieved
| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| | | | ✅/❌ |

### Decision
- [ ] Approve for deployment
- [ ] Requires iteration: [what]
- [ ] Rejected: [why]
```

---

## Enterprise Context Placement

Use 🏢 callouts in these files:

| File | Enterprise Context |
|------|-------------------|
| `evaluatorSKILL.md` | Audit trails for compliance |
| `003-model-selection.md` | Total cost of ownership |
| `model-card.md` | Compliance documentation |
| `HISTORY.md` | Decision rationale for future maintainers |

---

# Progressive Disclosure Reference

Use 💡 callouts throughout lessons:

```markdown
> 💡 **Progressive Disclosure:** [Specific example of hint-at-right-time]
```

| Module | Progressive Disclosure Example |
|--------|-------------------------------|
| 1.3 | Don't dump MLflow/Kubeflow upfront; mention when you need scale |
| 1.5 | Synthetic data option — hint that it exists, explain when asked |
| 2.2 | Experiment proposal is "instructions decided to be read" |
| 2.3 | ml-advisor hints to specific files, not all options |
| 3.1 | ml-advisor explains encoding options only when asked |
| 4.2 | Model options explained when exploring, not upfront |
| 4.3 | Class imbalance solutions revealed as problem is discovered |
| 4.4 | Alternative problems available but not required |
| 5.2 | Production monitoring tools mentioned, not taught |
| 5.4 | Retraining complexity scales with organizational needs |
| 6.1 | Trade-off analysis lives in experiment file, referenced from AGENTS.md |
| 6.3 | API contract is progressive disclosure for Course 4 |

---

# Time Breakdown

| Module | Duration | Focus | Hands-On Level |
|--------|----------|-------|----------------|
| **1: What Carries Forward** | 1.5 hrs | Patterns, setup | Medium |
| **2: ML Advisor Pattern** | 1.5 hrs | Advisor, proposals | Medium |
| **3: Feature Engineering** | 1.5 hrs | Features | High |
| **4: Model Training** | 2 hrs | Training | High |
| **5: Evaluation Gates** | 1.25 hrs | Concepts, templates | Low (conceptual) |
| **6: Selection & Handoff** | 1.25 hrs | ROI, documentation | Low (templates) |
| **Fast Track** | 2 hrs | (subset) | Medium |
| **Total** | ~9 hrs | | |

---

# Appendix A: Agent Definitions Summary

| Agent | Type | Tools | Model Tier | Key Restriction |
|-------|------|-------|------------|-----------------|
| **ml-advisor** | Advisor | read, search, fetch | Balanced | Cannot modify code |
| **feature-engineer** | Doer | read, edit, terminal | Fast | Must follow proposal |
| **model-trainer** | Doer | read, edit, terminal | Balanced | Cannot change metrics |
| **evaluator** | Gate | read, search, terminal | Fast | Read-only evaluation |
| **reviewer** | Gate | read, search, githubRepo | Balanced | Cannot approve own work |

---

# Appendix B: scikit-learn Quick Reference

**The Universal Pattern:**
```python
# All sklearn estimators follow this pattern
model.fit(X_train, y_train)    # Learn from data
model.predict(X_test)          # Make predictions
model.score(X_test, y_test)    # Evaluate

# All sklearn transformers follow this pattern
transformer.fit(X_train)       # Learn parameters
transformer.transform(X_test)  # Apply transformation
transformer.fit_transform(X)   # Both at once
```

**Common Models by Problem Type:**

| Problem | Models to Consider | Start With |
|---------|-------------------|------------|
| **Regression** | LinearRegression, Ridge, Lasso, RandomForestRegressor, GradientBoostingRegressor | LinearRegression |
| **Binary Classification** | LogisticRegression, RandomForestClassifier, GradientBoostingClassifier | LogisticRegression |
| **Multi-class Classification** | Same as binary (sklearn handles it) | LogisticRegression |
| **Clustering** | KMeans, DBSCAN, AgglomerativeClustering | KMeans |

**Key Metrics:**

| Problem | Metrics | When to Use |
|---------|---------|-------------|
| **Regression** | RMSE, MAE, R² | R² for overall fit, RMSE for error magnitude |
| **Classification (balanced)** | Accuracy, F1 | Accuracy is fine when classes are balanced |
| **Classification (imbalanced)** | Precision, Recall, F1, AUC-ROC | Never use accuracy alone |

---

# Appendix C: Connects From / Connects To

## Connects From (Course 2)
- Clean, validated dataset (`data/features/`)
- Data quality patterns → input validation for ML
- Schema contracts → feature expectations
- **Advisor pattern** → ml-advisor extends data-advisor
- **Progressive disclosure** → continues with 💡 callouts
- **ROI trade-off analysis** → model selection decisions
- **Focused proposals** → experiment proposals
- HISTORY.md → continues agent memory

## Connects To (Course 4)
- Trained model artifacts
- Prediction function to wrap in API
- Input/output schemas (feature names, expected ranges)
- Model evaluation metrics and thresholds
- API contract defining endpoint interface
- Model card documenting model for consumers
- Advisor pattern → api-advisor extends it
- Progressive disclosure → continues
- Proposal pattern → API design proposals

---

# Appendix D: Common Agent Conversations

Reference these patterns when creating ml-advisor responses.

## Pattern: Exploring Options
```
Human: "I want to do X. What should I consider?"
ml-advisor: 
1. Acknowledge the goal
2. Present 2-4 options with trade-offs
3. Explain when each option is best
4. Recommend a starting point
5. Offer to help with next step
```

## Pattern: Interpreting Results
```
Human: "I got [metric] = [value]. Is that good?"
ml-advisor:
1. Provide context for the metric
2. Give benchmark ranges
3. Ask clarifying questions about their specific case
4. Suggest next steps based on the result
```

## Pattern: Handling Failure
```
Human: "My model failed / didn't work / has bad results"
ml-advisor:
1. Normalize failure as part of the process
2. Diagnose: What specifically failed?
3. Present options for improvement
4. Emphasize documentation value
5. Guide toward next experiment proposal
```

## Pattern: Teaching Concepts
```
Human: "What is [ML concept]?"
ml-advisor:
1. Simple definition first
2. Analogy to something familiar
3. Why it matters for their problem
4. Concrete example with code if helpful
5. Pointer to more depth if interested
```

## Pattern: Enterprise Context
```
Human: "How do I decide [business decision]?"
ml-advisor:
1. Acknowledge it's a business decision, not just technical
2. List factors to consider
3. Ask clarifying questions about their context
4. Provide framework for decision
5. Emphasize documentation
```

---

# Appendix E: Synthetic Data Quick Reference

When learners need data, ml-advisor can help generate synthetic datasets.

## Seasonal Sales Data (Regression)
```python
import pandas as pd
import numpy as np

def generate_sales_data(n_months=36, random_state=42):
    """Generate synthetic monthly sales data with seasonal patterns."""
    np.random.seed(random_state)
    
    dates = pd.date_range(start='2021-01-01', periods=n_months, freq='M')
    
    # Base trend (growing 2% per month)
    trend = np.linspace(10000, 10000 * (1.02 ** n_months), n_months)
    
    # Seasonal pattern (Q4 spike, Q1 dip)
    seasonal = np.array([
        -0.15, -0.10, 0.0,    # Q1: post-holiday slump
        0.05, 0.10, 0.05,      # Q2: steady
        0.0, -0.05, 0.10,      # Q3: back-to-school
        0.15, 0.25, 0.35       # Q4: holiday spike
    ] * (n_months // 12 + 1))[:n_months]
    
    # Combine with noise
    sales = trend * (1 + seasonal) + np.random.normal(0, 500, n_months)
    
    return pd.DataFrame({
        'date': dates,
        'month': dates.month,
        'quarter': dates.quarter,
        'year': dates.year,
        'sales': sales.round(2)
    })
```

## Fraud Detection Data (Classification)
```python
def generate_fraud_data(n_transactions=10000, fraud_rate=0.02, random_state=42):
    """Generate synthetic transaction data with ~2% fraud."""
    np.random.seed(random_state)
    
    n_fraud = int(n_transactions * fraud_rate)
    n_legit = n_transactions - n_fraud
    
    # Legitimate transactions
    legit = pd.DataFrame({
        'amount': np.random.lognormal(4, 1, n_legit),  # Most are small
        'hour': np.random.choice(range(8, 22), n_legit),  # Business hours
        'is_international': np.random.choice([0, 1], n_legit, p=[0.9, 0.1]),
        'is_fraud': 0
    })
    
    # Fraudulent transactions (different patterns)
    fraud = pd.DataFrame({
        'amount': np.random.lognormal(6, 1.5, n_fraud),  # Larger amounts
        'hour': np.random.choice(range(0, 24), n_fraud),  # Any hour
        'is_international': np.random.choice([0, 1], n_fraud, p=[0.5, 0.5]),
        'is_fraud': 1
    })
    
    return pd.concat([legit, fraud]).sample(frac=1, random_state=random_state)
```

## E-commerce Purchase Data (Classification)
```python
def generate_ecommerce_data(n_customers=1000, n_products=100, random_state=42):
    """Generate synthetic purchase history for product recommendations."""
    np.random.seed(random_state)
    
    categories = ['Electronics', 'Clothing', 'Home', 'Books', 'Sports']
    
    # Customer preferences (each customer has category affinities)
    customer_prefs = np.random.dirichlet(np.ones(5), n_customers)
    
    purchases = []
    for cust_id in range(n_customers):
        n_purchases = np.random.poisson(10)  # ~10 purchases per customer
        for _ in range(n_purchases):
            category = np.random.choice(categories, p=customer_prefs[cust_id])
            purchases.append({
                'customer_id': cust_id,
                'category': category,
                'amount': np.random.lognormal(3, 1),
                'purchased': 1
            })
    
    return pd.DataFrame(purchases)
```

## Customer Churn Data (Classification)
```python
def generate_churn_data(n_customers=5000, churn_rate=0.15, random_state=42):
    """Generate synthetic subscription data for churn prediction."""
    np.random.seed(random_state)
    
    # Generate customer features
    tenure = np.random.exponential(24, n_customers)  # months
    monthly_charges = np.random.uniform(20, 100, n_customers)
    total_charges = tenure * monthly_charges * np.random.uniform(0.9, 1.1, n_customers)
    support_tickets = np.random.poisson(2, n_customers)
    
    # Churn probability increases with:
    # - Lower tenure
    # - Higher monthly charges
    # - More support tickets
    churn_score = (
        -0.05 * tenure +
        0.02 * monthly_charges +
        0.1 * support_tickets +
        np.random.normal(0, 1, n_customers)
    )
    churn_prob = 1 / (1 + np.exp(-churn_score))
    churn = (np.random.random(n_customers) < churn_prob).astype(int)
    
    return pd.DataFrame({
        'tenure_months': tenure.round(1),
        'monthly_charges': monthly_charges.round(2),
        'total_charges': total_charges.round(2),
        'support_tickets': support_tickets,
        'churned': churn
    })
```

**Tell learners:**
> "These generators create realistic patterns for learning. In production, you'd use real data — but the modeling process is identical."

---

# Appendix F: Enterprise Context Callouts

Use 🏢 callouts for enterprise context:

```markdown
> 🏢 **Enterprise Context:** [Enterprise-specific insight]
```

| Module | Enterprise Context |
|--------|-------------------|
| 5.1 | No expectation of perfection — monitoring > prediction |
| 5.2 | Regulated industries require evaluation audit trails |
| 5.4 | Retraining triggers are business decisions |
| 6.1 | Model selection includes maintenance burden and team capabilities |
| 6.2 | Documentation is for the person who deploys, not who trains |

---

*Course 3 Canvas v3.1*
*Minor updates from series oversight feedback:*
*- Added Progressive Disclosure Hints table to Module 2.3*
*- Added explicit skill file Format template*
*- Added explicit Experiment Proposal Format with Retraining Triggers*
*- Added Enterprise Context Placement guide*
*- Added TEMPLATE-experiment-proposal.md to artifacts*
*Follows spec-driven AI development methodology*
*Connects: Course 2 (Data Platform) → Course 3 (ML Pipelines) → Course 4 (API & Agents)*
