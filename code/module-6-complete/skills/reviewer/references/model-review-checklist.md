# Model Review Checklist

Use this checklist when reviewing trained models before they proceed to deployment or further use.

## Evaluation Results

- [ ] Evaluation has been completed
- [ ] Model PASSED evaluation (metrics meet success criteria)
- [ ] Evaluation report is clear and complete
- [ ] Evaluation results are reproducible

## Training Quality

- [ ] Cross-validation was performed (cv=5 or higher)
- [ ] Cross-validation results are documented
- [ ] Model is saved with proper version number
- [ ] Model file exists and is readable
- [ ] Model matches experiment proposal exactly

## Code Quality

- [ ] Training code is in `src/models/train.py`
- [ ] Code follows project conventions
- [ ] Code is documented with comments
- [ ] No hardcoded values (config-driven)
- [ ] Reproducible from the code and proposal

## Data Integrity

- [ ] No obvious data leakage detected
- [ ] Training and test data are properly separated
- [ ] Feature engineering matches proposal
- [ ] Data transformations are documented

## Documentation

- [ ] HISTORY.md has been updated
- [ ] Model card or description exists
- [ ] Training parameters are documented
- [ ] Known limitations are noted
- [ ] Retraining triggers are clear

## Governance

- [ ] Proposal has been approved
- [ ] All code changes have been reviewed
- [ ] No breaking changes to interfaces
- [ ] Deployment checklist is complete

---

## Recommendation

Based on the above checklist:
- [ ] **APPROVED** — Ready for deployment
- [ ] **APPROVED WITH CAUTION** — Approved but monitor closely in production
- [ ] **REQUEST CHANGES** — See findings below before proceeding

## Findings

[Document any checklist items marked ❌, concerns, or issues that must be addressed]
