# Review Report Template

Use this template to document review findings. Be clear and actionable for the human decision-maker.

## Template

```markdown
# Review: [What's being reviewed]

**Reviewer:** reviewer agent
**Date:** [timestamp]
**Type:** [Experiment Proposal / Model / Code]

## Checklist

[Copy the completed checklist from the appropriate reference file, showing ✅/❌ for each item]

### Summary
- Items checked: [number]
- Items passed: [number]
- Items failed: [number]

## Findings

[List any issues found during review. Be specific:]

### Critical Issues
- [Issue and why it's blocking]
- [Issue and why it's blocking]

### Suggestions for Improvement
- [Suggestion with context]
- [Suggestion with context]

## Recommendation

Based on the checklist and findings above:

- [ ] **APPROVED** — [Brief reasoning]
- [ ] **APPROVED WITH NOTES** — [Approved but with feedback for future work]
- [ ] **REQUEST CHANGES** — [What must be fixed before approval]

### Next Steps

If APPROVED:
- Ready for [merge / deployment / model training / next review gate]

If REQUEST CHANGES:
- Please address [specific items from findings]
- Resubmit for review when complete
```

## Guidance

- **Be specific** — Instead of "code quality issues," say "Variables X and Y should be renamed for clarity"
- **Be actionable** — Reviewers should be able to act on your feedback
- **Separate blocking from nice-to-have** — Critical issues prevent approval, suggestions don't
- **Reference the proposal** — Link back to what was approved
- **Be respectful** — Feedback is about the work, not the person
