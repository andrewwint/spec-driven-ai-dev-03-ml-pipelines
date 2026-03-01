# Evaluation Report Template

Use this template to document model evaluation results. This serves as your audit trail for regulated environments.

## Template

```markdown
# Evaluation Report: [Experiment Name]

**Model:** [filename]
**Date:** [timestamp]
**Evaluator:** evaluator agent

## Results

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| [metric name] | [threshold] | [measured value] | ✅/❌ |
| [metric name] | [threshold] | [measured value] | ✅/❌ |

## Overall: PASSED / FAILED

## Details

[Observations, warnings, interesting patterns]

### Cross-Validation Results (if applicable)
- Mean score: [value]
- Std deviation: [value]
- Range: [min] - [max]

## Next Steps

- If PASSED: Ready for review
- If FAILED: [What specifically needs to be addressed]
```

## Guidance

- **Be specific** about metric values, not just "good" or "bad"
- **Link back** to the experiment proposal
- **Document edge cases** — If a metric barely passes/fails, note it
- **Include context** — What was the data size? Any preprocessing issues?
- **Make it clear** whether PASSED means ready for review or needs investigation
