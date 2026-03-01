# Module 1: Setup and Exploration

## Module 1: What Carries Forward
**Duration:** ~1.5 hours | **Tag:** `module-1-setup`

### Learning Objectives
- Recall Course 2 patterns that continue (advisor, progressive disclosure, proposals)
- Understand ML through the "context is attention" lens
- Position this course within industry ML tooling
- Set up the ML pipeline environment

### Lessons

#### 1.1 Course 2 Refresher — Patterns That Continue (20 min)
**Content:**
- Quick review: What worked in Course 2?
- The four patterns that carry forward:

| Pattern | Course 2 | Course 3 |
|---------|----------|----------|
| **Advisor** | data-advisor taught data concepts | ml-advisor teaches ML concepts |
| **Progressive Disclosure** | Hints to read schema docs | Hints to read experiment docs |
| **Focused Proposals** | Schema contracts, one at a time | Experiment proposals, one hypothesis |
| **ROI Trade-off** | Deployment decisions | Model selection decisions |

- HISTORY.md continues — agent memory persists across courses
- DARE model continues with ML-specific applications

[📸 Screenshot: HISTORY.md from Course 2 with data pipeline decisions]

**Key Point:**
> "You've already learned 80% of the methodology. Now we apply it to a new domain."

---

#### 1.2 ML Is Not Magic — Same Chunk-Verify-Review Pattern (20 min)
**Content:**
- Demystifying ML for developers
- The workflow you already know:

```
Course 2 (Data):
  Raw Data → Clean → Transform → Validate → Output
  
Course 3 (ML):
  Features → Train → Evaluate → Validate → Model
```

- Same pattern, different vocabulary:

| Data Pipeline Term | ML Pipeline Term |
|--------------------|------------------|
| Schema validation | Feature validation |
| Data quality gates | Model evaluation gates |
| Transform function | Training function |
| Output artifact | Model artifact |

- Why this matters: You can use agents to navigate ML without being an ML expert

[📊 Diagram: Side-by-side comparison of data pipeline and ML pipeline]

---

#### 1.3 Industry Context — Where This Fits (15 min)
**Content:**
- What industry uses vs. what we build:

| Our Approach | Industry Tool | Why We Choose Ours |
|--------------|---------------|-------------------|
| `experiments/` folder | MLflow experiment tracking | Manual but explicit — you see everything |
| pytest for model tests | fmeval, deepchecks | Teaches the evaluation concept |
| Makefile orchestration | Kubeflow, SageMaker Pipelines | Focus on ML logic, not orchestration |
| Manual model versioning | MLflow model registry | You understand what's happening |

- **The promise:** These patterns transfer when you need scale
- When to graduate to industry tools (team size, experiment volume, compliance needs)

> 💡 **Progressive Disclosure:** We don't dump MLflow, Kubeflow, and fmeval tutorials on you. When you need them, you'll recognize the patterns.

**Callout:**
> "If you need experiment tracking at scale, learn MLflow. If you need evaluation frameworks, look at fmeval (for LLMs) or deepchecks. The thinking is the same."

---

#### 1.4 ML Through the "Context is Attention" Lens (20 min)
**Content:**
- The Course Throughline applied to ML:

| Question | Data Pipeline Answer | ML Pipeline Answer |
|----------|---------------------|-------------------|
| What context does the system need? | Schema, validation rules | Features, labels, hyperparameters |
| What should it pay attention to? | Data quality issues | Evaluation metrics, overfitting signals |
| What can be ignored? | Irrelevant columns | Non-predictive features |

- **Model context window:**
  - Features = what the model "sees"
  - Labels = what it's trying to predict
  - Hyperparameters = configuration attention
  - Evaluation metrics = feedback attention

- Why feature selection is attention management
- Why hyperparameter tuning is context optimization

[📊 Diagram: "Context Window" for a model — features, labels, hyperparameters, metrics]

**Key Insight:**
> "Feature engineering is deciding what context the model should attend to. Same skill you use when writing prompts."

---

#### 1.5 Environment Setup & Data Import (15 min)
**Content:**
- Clone and setup:
```bash
git clone https://github.com/andrewwint/spec-driven-ai-dev-03-ml-pipelines
cd spec-driven-ai-dev-03-ml-pipelines
git checkout module-1-setup
uv pip install -r requirements.txt
```

- Import data from Course 2 (or use provided sample)
- Verify project structure:
```
ml-pipeline/
├── AGENTS.md
├── HISTORY.md
├── data/
│   └── features/          # ← From Course 2
├── experiments/
│   └── .gitkeep
└── skills/
    └── ml-advisorSKILL.md
```

- Pre-configured: Makefile, pre-commit hooks (same as Course 2)
- First entry in HISTORY.md: "Continuing from Course 2 data pipeline"

> 💡 **Progressive Disclosure — Synthetic Data Option:** If you didn't complete Course 2 or want different data for your ML experiments, ask ml-advisor: *"Help me create synthetic sales data for a regression problem"* or *"Generate synthetic transaction data for fraud detection."* Synthetic data is a standard ML practice for learning and prototyping — you'll see it used throughout industry for testing and development.

[📸 Screenshot: Project structure after setup]
[✅ Checkpoint: module-1-setup]

---

