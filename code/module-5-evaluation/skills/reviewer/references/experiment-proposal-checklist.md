# Experiment Proposal Review Checklist

Use this checklist when reviewing experiment proposals before they proceed to implementation.

## Hypothesis and Goal

- [ ] Hypothesis is clear and testable
- [ ] Hypothesis is stated as a falsifiable claim (not just "try X")
- [ ] Expected outcome is defined
- [ ] Business value is explained (why do we care about this?)

## Success Criteria

- [ ] Success criteria are specific and measurable
- [ ] Success criteria are realistic given data size/quality
- [ ] Criteria include both primary metric and any guardrails
- [ ] Trade-offs are understood (precision vs. recall, accuracy vs. speed, etc.)

## Data Requirements

- [ ] Data requirements are documented
- [ ] Data availability is confirmed
- [ ] Data size is adequate for the approach
- [ ] Data quality assumptions are stated
- [ ] Any synthetic data needs are identified

## Approach

- [ ] Approach is appropriate for the problem
- [ ] Model type or algorithm is justified
- [ ] Hyperparameter ranges are reasonable
- [ ] No obvious data leakage in the approach
- [ ] Approach builds on prior work or explains why not

## Validation Strategy

- [ ] Validation method is specified (cross-validation, hold-out, time-series split, etc.)
- [ ] Validation matches problem type (classification, regression, time-series)
- [ ] Test data will be properly isolated

## Process and Safety

- [ ] Retraining triggers are defined (data drift, performance degradation, time interval)
- [ ] Rollback plan exists if model performs poorly in production
- [ ] Any manual intervention steps are documented
- [ ] Team has capacity to implement

## Sign-Off

- [ ] Proposal is ready to hand off to feature engineer (if needed)
- [ ] Proposal is ready to hand off to model trainer
- [ ] No blockers identified

---

## Recommendation

Based on the above checklist:
- [ ] **APPROVED** — Ready for implementation
- [ ] **APPROVED WITH NOTES** — Approved but capture feedback for future iterations
- [ ] **REQUEST CHANGES** — See findings below before proceeding

## Findings

[Document any checklist items marked ❌, blocking issues, or suggestions for improvement]
