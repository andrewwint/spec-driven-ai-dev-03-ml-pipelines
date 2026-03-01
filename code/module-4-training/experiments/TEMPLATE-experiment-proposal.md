# Experiment Proposal Template

> Copy this template to create new experiment proposals.
> Name format: `NNN-short-description.md` (e.g., `001-baseline-classifier.md`)

---

# Experiment: [Name]

**Date:** [YYYY-MM-DD]
**Author:** [Name]
**Status:** [ ] Proposed → [ ] Approved → [ ] Running → [ ] Complete

## Hypothesis

[What are we testing? One hypothesis at a time.]

> "If we [do X], then [Y will happen], because [reasoning]."

## Data Requirements

| Requirement | Value |
|-------------|-------|
| Dataset | [name/source] |
| Size | [rows] |
| Features | [list key features] |
| Target | [column name] |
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
- **Hyperparameters:** [list key params]

### Validation
- **Method:** [e.g., 5-fold cross-validation, stratified]
- **Holdout:** [test set size]

### Features
- [List features to include]
- [Note any engineering needed]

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
- **Rollback command:** `make rollback MODEL=vX`
- **Fallback:** [alternative approach]

## Resource Estimates

| Resource | Estimate |
|----------|----------|
| Training time | [minutes/hours] |
| Compute cost | [$ or tier] |
| Engineering time | [hours] |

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

### Key Findings
- [Finding 1]
- [Finding 2]

### Decision
- [ ] Approve for deployment
- [ ] Requires iteration: [what needs to change]
- [ ] Rejected: [why]

### Next Steps
- [Action item 1]
- [Action item 2]
