# Spec-Driven AI Development — Course 3: ML Pipelines & Model Development

ML is not magic — it follows the same chunk-verify-review pattern. Experiments are proposals. Models are code that needs testing.

## Prerequisites

- **Course 1: Foundations** (required)
  - `.agent.md` format
  - DARE model
  - Proposal pattern
  - HISTORY.md pattern
- **Course 2: Data Platform** (recommended)
  - Advisor pattern
  - Progressive disclosure
  - ROI trade-off analysis
- Python 3.11+
- VS Code with GitHub Copilot

## How To Use This Repo

Each folder in `code/` is a **complete snapshot** of the project at that module's checkpoint. You don't build on the previous folder — each one stands alone.

**Option A: Follow along**  
Download `attachments/ml-pipeline-starter.zip`, unzip it, and build alongside the lectures.

**Option B: Jump to a module**  
Copy any module folder as your starting point:

```bash
cp -r code/module-3-features/ my-project/
cd my-project/
uv pip install -r requirements.txt
```

**Option C: Compare your work**  
Diff your project against the reference:

```bash
diff -r my-project/ code/module-4-training/
```

## Course Modules

| #   | Module                 | Folder                  | Duration |
| --- | ---------------------- | ----------------------- | -------- |
| 1   | What Carries Forward   | `module-1-setup/`       | 90 min   |
| 2   | The ML Advisor Pattern | `module-2-exploration/` | 90 min   |
| 3   | Feature Engineering    | `module-3-features/`    | 90 min   |
| 4   | Model Training         | `module-4-training/`    | 120 min  |
| 5   | Evaluation Gates       | `module-5-evaluation/`  | 75 min   |
| 6   | Selection & Handoff    | `module-6-complete/`    | 75 min   |

**Total: ~9 hours**

## What You'll Build

- **Regression model:** Seasonal sales prediction
- **Classification model:** Fraud detection (with class imbalance handling)
- **Full documentation:** Experiment proposals, model cards, API contracts

## Agent Team

| Agent            | Type    | Model Tier | Purpose                         |
| ---------------- | ------- | ---------- | ------------------------------- |
| ml-advisor       | Advisor | Balanced   | Teaches ML concepts (read-only) |
| feature-engineer | Doer    | Fast       | Creates and transforms features |
| model-trainer    | Doer    | Balanced   | Trains models per proposals     |
| evaluator        | Gate    | Fast       | Read-only model evaluation      |
| reviewer         | Gate    | Balanced   | Reviews experiments (read-only) |

## Tech Stack

| Tool           | Purpose                    |
| -------------- | -------------------------- |
| Python 3.11+   | ML development             |
| scikit-learn   | Classical ML               |
| pandas / numpy | Data manipulation          |
| VS Code        | IDE + AI host              |
| GitHub Copilot | Agent runtime              |
| Make           | Deterministic verification |
| pytest         | Model testing              |
| ruff           | Python linting/formatting  |

## Series Overview

This is **Course 3 of 5** in the Spec-Driven AI Development series:

| Course              | Focus                        | Status             |
| ------------------- | ---------------------------- | ------------------ |
| 1. Foundations      | Thinking in Chunks           | ✅ Prerequisite    |
| 2. Data Platform    | Advisor Pattern              | ✅ Recommended     |
| **3. ML Pipelines** | **Experiments as Proposals** | **← you are here** |
| 4. API & Agents     | Production Services          | Next               |
| 5. DevOps           | CI/CD + Deployment           | Coming             |

**Connects From:** Course 2 provides clean dataset, Advisor pattern, progressive disclosure, ROI trade-off analysis.

**Connects To:** Course 4 receives trained model artifacts, `predict.py` interface, API contract, model card.

## Industry Context

We teach principles that transfer to industry tools:

| We Teach             | Industry Equivalent          |
| -------------------- | ---------------------------- |
| Experiment proposals | MLflow experiments           |
| Evaluation gates     | fmeval, ML testing           |
| Makefile pipelines   | Kubeflow/SageMaker Pipelines |
| Model cards          | Model registry documentation |

## Udemy Course

👉 [Spec-Driven AI Development: ML Pipelines & Model Development](#)

## License

[Choose your license]
