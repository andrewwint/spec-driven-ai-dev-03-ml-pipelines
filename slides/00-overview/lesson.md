# Course 3: ML Pipelines & Model Development — Development Canvas

> **Core Message:** ML is not magic — it follows the same chunk-verify-review pattern.
> Experiments are proposals. Models are code that needs testing.

---

## Course Overview

| Attribute | Value |
|-----------|-------|
| **Total Duration** | ~9 hours |
| **Modules** | 6 + Fast Track |
| **Prerequisites** | Course 1 (Foundations), Course 2 (Data Platform) |
| **Capstone** | Working Classification + Regression models with full experiment documentation |
| **Repo** | `spec-driven-ai-dev-03-ml-pipelines/` |

---

## What You're Really Learning

| Surface Topic | Actual Skill |
|---------------|--------------|
| Feature engineering | Using agents to learn unfamiliar ML concepts |
| Model training | Experiment proposals as decision documentation |
| Model evaluation | Evaluation gates as deterministic checkpoints |
| Model selection | ROI trade-off analysis (same pattern as Course 2) |

**You are NOT becoming an ML engineer.** You're learning to use agents to navigate domains you don't know deeply.

---

## Continuity from Course 2

| Course 2 Element | Course 3 Equivalent |
|------------------|---------------------|
| `data-advisorSKILL.md` | `ml-advisorSKILL.md` (same structure) |
| 💡 Progressive Disclosure callouts | Same format throughout |
| Module 6 ROI analysis | Model selection decision lesson |
| Focused Proposal Checklist | Experiment Proposal Checklist |
| Scope Creep Warning Signs | Same — applies to experiments |
| "What You're Really Learning" table | Same format, ML topics |
| Fast Track section | Same format for ML-experienced devs |
| Agent Team table with Model Tier | Same format, ML agents |

---

## Fast Track (For ML-Experienced Developers)

> **Time:** ~2 hours
> **For:** Developers who already know scikit-learn, feature engineering, and model evaluation

If you're comfortable with ML fundamentals, skip the teaching content and focus on the **spec-driven patterns**:

| Skip To | What You'll Learn | Time |
|---------|-------------------|------|
| **1.4** | How "context is attention" applies to ML | 15 min |
| **2.2** | Experiment proposals (ML version of focused proposals) | 20 min |
| **2.3** | ml-advisor progressive disclosure setup | 15 min |
| **4.2** | scikit-learn pipelines as "chunked" workflows | 20 min |
| **5.2** | Model drift and enterprise monitoring | 15 min |
| **5.4** | Retraining triggers as business decisions | 15 min |
| **6.1** | Model selection as ROI trade-off | 20 min |
| **6.3** | Connecting to Course 4 | 15 min |

**Fast Track Checkpoint:**
```bash
git checkout module-3-features  # Start with feature engineering done
```

Then build the training pipeline and evaluation gates yourself.

---

## Agent Team

| Agent | Type | Role | Tools | Model Tier |
|-------|------|------|-------|------------|
| **ml-advisor** | Advisor | Teaching ML concepts, experiment design | read, search, fetch | Balanced |
| **feature-engineer** | Doer | Creates and transforms features | read, edit, terminal | Fast |
| **model-trainer** | Doer | Trains and saves models | read, edit, terminal | Balanced |
| **evaluator** | Gate | Read-only model evaluation | read, search, terminal | Fast |
| **reviewer** | Gate | Reviews ML code and experiments | read, search, githubRepo | Balanced |

**Model Tier Principle:** Use the cheapest model that can do the job.
- **Balanced** = Needs nuanced reasoning (teaching ML concepts, reviewing experiment design)
- **Fast** = Structured tasks with clear inputs/outputs (feature transforms, running evaluations)

---

## Git Tag Checkpoints

```bash
git checkout module-1-setup       # Environment ready
git checkout module-2-exploration # Data analysis, experiment template
git checkout module-3-features    # Feature pipeline complete
git checkout module-4-training    # Models trained
git checkout module-5-evaluation  # Evaluation gates working
git checkout module-6-complete    # Full pipeline, ready for Course 4
```

---

# Module Breakdown

