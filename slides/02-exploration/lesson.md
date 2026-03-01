# Module 2: The ML Advisor Pattern

## Module 2: The ML Advisor Pattern
**Duration:** ~1.5 hours | **Tag:** `module-2-exploration`

### Learning Objectives
- Extend the advisor pattern for ML domains
- Create experiment proposals (ML version of focused proposals)
- Configure progressive disclosure hints for ML topics

### Lessons

#### 2.1 Introducing ml-advisor — Teaching, Not Implementing (25 min)
**Content:**
- Review: What made data-advisor effective in Course 2?
- ml-advisor extends the pattern for ML
- **Key distinction:** Advisor reads and explains; Doer writes and runs
- When to use ml-advisor vs. doing it yourself

**Example Conversation — Exploring a New Domain:**
```
Human: "I need to predict customer churn but I'm not sure where to start. 
What kind of ML problem is this?"

ml-advisor: "Customer churn prediction is a **classification** problem — 
you're predicting a category (will churn / won't churn) rather than 
a number.

Here's how I'd think about it:

**Why classification?**
- Your target is binary: churned (1) or retained (0)
- You want probability scores to prioritize outreach

**Similar problems you might recognize:**
- Spam detection (spam / not spam)
- Fraud detection (fraudulent / legitimate)
- Medical diagnosis (positive / negative)

**Key questions before we start:**
1. How imbalanced is your data? (What % actually churns?)
2. What's worse: missing a churner or annoying a loyal customer?
3. Do you need to explain WHY someone might churn?

Want me to help you explore the data first, or draft an experiment 
proposal for a baseline classifier?"
```

[📸 Screenshot: ml-advisor explaining cross-validation concept]

**Demo:**
> Human: "What's the difference between classification and regression?"
> ml-advisor: [Explains with examples relevant to course dataset]

---

#### 2.2 Experiment Proposals — One Hypothesis at a Time (25 min)
**Content:**
- Focused proposals (Course 2) → Experiment proposals (Course 3)
- **Same pattern, ML vocabulary:**

| Focused Proposal (Data) | Experiment Proposal (ML) |
|------------------------|-------------------------|
| "Add schema validation for customer_id" | "Test if adding purchase_frequency improves accuracy" |
| One change at a time | One hypothesis at a time |
| Success criteria defined upfront | Evaluation metrics defined upfront |

- Why this matters: Decisions documented BEFORE training
- ml-advisor helps draft proposals; human approves

[📸 Screenshot: ml-advisor reviewing an experiment proposal]
[💻 Code: experiments/001-baseline-classifier.md]

> 💡 **Progressive Disclosure:** The experiment proposal is "instructions decided to be read." Future agents load this context when starting training — not every message.

---

#### 2.3 Progressive Disclosure for ML Topics (20 min)
**Content:**
- How ml-advisor uses progressive disclosure
- The five disclosure methods applied to ML:

| Method | ML Example |
|--------|------------|
| **Loaded upfront** | Minimal agent definitions in AGENTS.md |
| **Decided to be read** | "For feature scaling, see notebooks/02-*" |
| **Discovered** | Agent learns from existing experiment results |
| **Triggered** | `make evaluate` fires evaluation instructions |
| **Given in feedback** | "Model accuracy 65% — below 70% threshold" |

[📸 Screenshot: ml-advisor saying "For cross-validation patterns, check experiments/001-baseline-classifier.md"]

**ml-advisor Progressive Disclosure Hints Table:**

Include this in the agent definition — when the human asks about specific topics, point them to relevant docs:

| Topic | Suggest Reading |
|-------|-----------------|
| Feature engineering patterns | `docs/patterns/feature-patterns.md` |
| Prior experiment results | `experiments/` folder |
| Hyperparameter conventions | Check existing experiments |
| Synthetic data generation | `src/data/synthetic.py` |
| Model drift concepts | `src/monitoring/drift_detection.py` |
| Evaluation criteria | Current experiment proposal |
| API handoff preparation | `docs/api-contract.yaml` |

**Key Point:**
> "Don't dump every ML concept into the agent definition. Hint at the right time."

---

#### 2.4 Data Exploration with Advisor Guidance (20 min)
**Content:**
- Creating the first analysis notebook with ml-advisor help
- `notebooks/01-data-analysis.ipynb`:
  - Load features from Course 2
  - Target variable distribution
  - Feature correlations
  - Missing value analysis
  - ml-advisor explains what to look for

**Example Conversation — Exploring Data:**
```
Human: "I loaded the data. What should I look at first?"

ml-advisor: "Great! For any ML project, I'd check these things first:

1. **Target distribution** — Is it balanced?
   ```python
   df['target'].value_counts(normalize=True)
   ```
   If one class is <20%, you have imbalance to handle.

2. **Missing values** — How much is missing?
   ```python
   df.isnull().sum() / len(df) * 100
   ```
   >5% missing in a feature needs a strategy.

3. **Feature correlations** — What's predictive?
   ```python
   df.corr()['target'].sort_values()
   ```
   High correlation = good candidate feature.

Run these and tell me what you find. I'll help interpret the results."
```

- Recording findings in HISTORY.md

[📸 Screenshot: Jupyter notebook with correlation heatmap]
[📸 Screenshot: HISTORY.md entry from exploration session]
[✅ Checkpoint: module-2-exploration]

---

