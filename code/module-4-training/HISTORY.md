# Project History

This file captures the project narrative, decisions, and context.
It serves as persistent memory for AI agents across sessions.

---

## Session: Project Initialization

**Date:** [YYYY-MM-DD]

### Continuing from Course 2

- **Data source:** Customer sales data from Course 2 (or synthetic)
- **Advisor pattern:** ml-advisor extends data-advisor
- **Proposal pattern:** Experiment proposals follow focused proposal format
- **Quality gates:** Evaluation gates extend data quality gates

---

## Session: Feature Engineering

**Date:** [YYYY-MM-DD]

### Decisions Made

#### Decision: Feature Scaling Approach
- **Options:** StandardScaler vs MinMaxScaler vs RobustScaler
- **Chosen:** StandardScaler
- **Rationale:** Works well for most algorithms, handles outliers reasonably
- **Trade-off:** May not preserve feature ranges

### Agent Activity
- `ml-advisor` explained scaling options
- `feature-engineer` implemented pipeline
- Tests pass: `make test-features`

---

## Session: Model Training

**Date:** [YYYY-MM-DD]

### Experiments Completed

1. **001-seasonal-sales-regression.md**
   - Result: R² = 0.74, RMSE = 1,250
   - Status: ✅ Passed success criteria

2. **002-fraud-detection-classifier.md**
   - Result: F1 = 0.71, Recall = 0.68
   - Status: ✅ Passed success criteria

### Decision: Model Selection
- See `experiments/003-model-selection.md` for full ROI analysis
- **Selected:** Random Forest for fraud detection
- **Rationale:** Best balance of performance and interpretability

---

## Session: Model Ready for API Integration

**Date:** [YYYY-MM-DD]

### Summary
Completed ML pipeline. Model ready for Course 4 integration.

### Artifacts Delivered

| Artifact | Location | Verified |
|----------|----------|----------|
| Trained model | models/fraud_classifier_v1.pkl | ✅ |
| Prediction function | src/models/predict.py | ✅ |
| API contract | docs/api-contract.yaml | ✅ |
| Model card | docs/model-card.md | ✅ |

### Key Decisions for Future Reference

1. **Model choice:** Random Forest over XGBoost
   - Rationale: Better interpretability
   - Trade-off: ~2% lower accuracy
   - See: experiments/003-model-selection.md

2. **Retraining:** Monthly scheduled review
   - Triggers defined in experiment proposals
   - Owner: ML team

### Open Items for Course 4
- [ ] API endpoint design
- [ ] Authentication
- [ ] Rate limiting
- [ ] Monitoring integration

---

## Decisions Log Template

```markdown
### Decision: [Title]
**Date:** [YYYY-MM-DD]
**Context:** [What prompted this]
**Options:**
1. [Option A] - [pros/cons]
2. [Option B] - [pros/cons]
**Decision:** [Choice]
**Rationale:** [Why]
**Trade-offs:** [What we gave up]
```

---

*Updated by both humans and agents.*
