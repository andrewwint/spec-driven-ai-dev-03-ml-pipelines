# Code Review Checklist

Use this checklist when reviewing code changes for feature engineering, training, or other implementations.

## Testing

- [ ] Tests exist for the code changes
- [ ] All tests pass locally (`make test`)
- [ ] Test coverage includes normal cases and edge cases
- [ ] Tests are deterministic (not flaky)

## Code Style and Quality

- [ ] Code follows project conventions
- [ ] Variable names are clear and descriptive
- [ ] Functions have docstrings
- [ ] Complex logic is explained with comments
- [ ] No obvious bugs or logic errors

## Dependencies

- [ ] No unnecessary dependencies added
- [ ] New imports are appropriate
- [ ] Dependencies are pinned in requirements.txt
- [ ] No circular imports

## Maintainability

- [ ] Code is DRY (doesn't repeat itself)
- [ ] Functions are focused (single responsibility)
- [ ] Magic numbers are extracted to constants or config
- [ ] Code is easy to understand for someone new to the project

## Configuration

- [ ] No hardcoded values in code
- [ ] Hyperparameters are config-driven
- [ ] File paths are configured
- [ ] Secrets are NOT in the code or git

## Performance

- [ ] Code is reasonably efficient
- [ ] No obvious performance bottlenecks
- [ ] Computationally expensive operations are expected
- [ ] Logging is not excessive

## Process

- [ ] Code matches approved proposal
- [ ] HISTORY.md is updated if applicable
- [ ] CHANGELOG.md documents the change
- [ ] No WIP or TODO comments left in code

---

## Recommendation

Based on the above checklist:
- [ ] **APPROVED** — Ready to merge
- [ ] **APPROVED WITH NOTES** — Ready to merge, but note suggestions for future work
- [ ] **REQUEST CHANGES** — See findings below before merging

## Findings

[Document any checklist items marked ❌ or suggestions for improvement]
