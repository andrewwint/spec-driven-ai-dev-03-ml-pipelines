# Appendices, References & Quick Start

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
