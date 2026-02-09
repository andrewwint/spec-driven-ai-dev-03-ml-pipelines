# Course 3: ML Pipelines & Model Development

> **Core Message:** ML is not magic — it follows the same chunk-verify-review pattern.

[![Course 3](https://img.shields.io/badge/Course%203-ML%20Pipelines-orange)](https://github.com/andrewwint/spec-driven-ai-dev-03-ml-pipelines)

---

## What You'll Build

A complete ML pipeline with:
- **Regression model:** Seasonal sales prediction
- **Classification model:** Fraud detection
- **Full documentation:** Experiment proposals, model cards, API contracts

## What You're Really Learning

| Surface Topic | Actual Skill |
|---------------|--------------|
| Feature engineering | Using agents to learn unfamiliar ML concepts |
| Model training | Experiment proposals as decision documentation |
| Model evaluation | Evaluation gates as deterministic checkpoints |
| Model selection | ROI trade-off analysis (same pattern as Course 2) |

**You are NOT becoming an ML engineer.** You're learning to use agents to navigate domains you don't know deeply.

---

## Quick Start

```bash
git clone https://github.com/andrewwint/spec-driven-ai-dev-03-ml-pipelines
cd spec-driven-ai-dev-03-ml-pipelines
uv pip install -r requirements.txt
make verify
```

---

## Fast Track (For ML-Experienced Developers)

If you're comfortable with scikit-learn and model evaluation:

| Skip To | What You'll Learn | Time |
|---------|-------------------|------|
| **Module 1.4** | "Context is attention" for ML | 15 min |
| **Module 2.2** | Experiment proposals | 20 min |
| **Module 5.2** | Model drift and monitoring | 15 min |
| **Module 6.1** | Model selection as ROI | 20 min |

```bash
git checkout module-3-features  # Start with features done
```

---

## Git Checkpoints

```bash
git checkout module-1-setup       # Environment ready
git checkout module-2-exploration # Data analysis, templates
git checkout module-3-features    # Feature pipeline complete
git checkout module-4-training    # Models trained
git checkout module-5-evaluation  # Evaluation gates working
git checkout module-6-complete    # Ready for Course 4
```

---

## Project Structure

```
ml-pipeline/
├── AGENTS.md              # Agent team documentation
├── HISTORY.md             # Project memory
├── experiments/           # Experiment proposals
├── src/
│   ├── data/             # Synthetic data generators
│   ├── features/         # Feature pipeline
│   ├── models/           # Training and prediction
│   ├── evaluation/       # Model evaluation
│   └── monitoring/       # Drift detection
├── models/               # Saved model artifacts
├── docs/                 # API contracts, model cards
└── .github/agents/       # Agent definitions
```

---

## Make Targets

```bash
make help       # Show all targets
make test       # Run all tests
make features   # Build feature pipeline
make train      # Train models
make evaluate   # Evaluate against criteria
make synthetic  # Generate synthetic data
```

---

## Connects To Course 4

**Artifacts for API integration:**
- `src/models/predict.py` — Prediction interface
- `docs/api-contract.yaml` — OpenAPI spec
- `docs/model-card.md` — Model documentation

---

*Part of the Spec-Driven AI Development course series.*
