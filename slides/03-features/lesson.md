# Module 3: Feature Engineering with AI Assistance

## Module 3: Feature Engineering with AI Assistance
**Duration:** ~1.5 hours | **Tag:** `module-3-features`

### Learning Objectives
- Use agents to learn feature engineering concepts
- Build the feature-engineer agent for implementation
- Create reproducible feature pipelines

### Lessons

#### 3.1 Feature Engineering — What Context Should the Model See? (20 min)
**Content:**
- Feature engineering as attention management:

| Human Attention | Model Attention |
|-----------------|-----------------|
| "Focus on these requirements" | "Focus on these features" |
| "Ignore irrelevant details" | "Drop non-predictive columns" |
| "Combine related concepts" | "Create interaction features" |

- Common feature engineering patterns
- ml-advisor explains concepts; feature-engineer implements

**Example Conversation — Learning Feature Engineering:**
```
Human: "I have a 'signup_date' column. How can I make this useful for the model?"

ml-advisor: "Raw dates aren't directly useful to most models, but you can 
extract meaningful features from them:

**Time-based features:**
- `days_since_signup` — How long they've been a customer
- `signup_month` — Captures seasonality (holiday signups behave differently)
- `signup_dayofweek` — Weekend vs weekday signups
- `signup_year` — Cohort effects (2020 COVID signups vs 2023)

**For seasonal sales prediction specifically:**
- `days_until_quarter_end` — Urgency effects
- `is_holiday_season` — Nov/Dec flag

**Example code:**
```python
df['days_since_signup'] = (pd.Timestamp.now() - df['signup_date']).dt.days
df['signup_month'] = df['signup_date'].dt.month
df['is_q4'] = df['signup_date'].dt.quarter == 4
```

Which of these seem relevant to your problem? I can help you decide 
which to include in your experiment proposal."
```

> 💡 **Progressive Disclosure:** ml-advisor doesn't explain all encoding options upfront. When you ask about categorical features, it explains relevant options.

---

#### 3.2 The feature-engineer Agent (25 min)
**Content:**
- Creating the first "Doer" agent for ML
- **Model tier: Fast** — feature transforms are structured, not ambiguous
- Handoff pattern: ml-advisor guides → human approves proposal → feature-engineer implements

[📸 Screenshot: feature-engineer creating scaling code]

---

#### 3.3 Building the Feature Pipeline (25 min)
**Content:**
- `notebooks/02-feature-engineering.ipynb`
- Converting notebook to script: `src/features/build_features.py`
- **Key insight:** The sklearn pipeline IS a chunked workflow
- Each transformer is a testable unit

[💻 Code: src/features/build_features.py]
[📊 Diagram: Feature pipeline as flow chart]

---

#### 3.4 Feature Validation as a Gate (20 min)
**Content:**
- Deterministic validation (the "D" in DARE)
- `tests/test_features.py`
- Running validation: `make features`, `make test`
- Recording in HISTORY.md

[📸 Screenshot: pytest output with feature tests passing]
[✅ Checkpoint: module-3-features]

---

