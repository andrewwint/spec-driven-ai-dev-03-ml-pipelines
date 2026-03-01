# AGENTS.md

> Human-readable documentation of the AI agents in this project.
> For agent definitions, see `.github/agents/*.agent.md` (legacy format)
> For skill definitions, see `skills/*/SKILL.md` (AgentSkills.io format)

---

## Agent Philosophy

1. **Context is Attention** — What you feed the agent determines what it can reason about
2. **DARE Model** — Deterministic first, AI for ambiguity, Review at boundaries, Escalate on failure
3. **Tool Restrictions** — Each agent has limited capabilities by design
4. **Handoffs** — Agents pass work to each other at defined boundaries

---

## Agent Team

| Agent | Type | Role | Tools | Model Tier |
|-------|------|------|-------|------------|
| **ml-advisor** | Advisor | Teaching ML concepts, experiment design | read, search, fetch | Balanced |
| **feature-engineer** | Doer | Creates and transforms features | read, edit, terminal | Fast |
| **model-trainer** | Doer | Trains models following proposals | read, edit, terminal | Balanced |
| **evaluator** | Gate | Read-only model evaluation | read, search, terminal | Fast |
| **reviewer** | Gate | Reviews experiments before merge | read, search, githubRepo | Balanced |

### Model Tier Principle

**Use the cheapest model that can do the job.**

| Tier | Cost | Use For |
|------|------|---------|
| **Fast** | $ | Structured tasks (feature transforms, running evaluations) |
| **Balanced** | $$ | Nuanced reasoning (teaching, reviewing experiments) |

---

## Agent Types

### Advisor Agents (Teaching)
- Help navigate unfamiliar ML domains
- Explain concepts and suggest approaches
- **Cannot modify code** — only guide
- Hand off to Doer agents when ready

### Doer Agents (Implementation)
- Write and modify code
- Run commands in terminal
- **Follow approved proposals exactly**
- Hand off to Gate agents for review

### Gate Agents (Quality)
- **Read-only access** — cannot modify files
- Validate against specs and criteria
- Approve or reject changes
- Escalate issues to humans

---

## Handoff Pattern

```
Human provides task
    ↓
ml-advisor explains/guides
    ↓
Human approves experiment proposal
    ↓
Doer agent implements
    ↓
evaluator validates
    ↓
reviewer checks
    ↓
Human approves
    ↓
Record in HISTORY.md
```

---

## DARE Model in ML

| Letter | Principle | This Project |
|--------|-----------|--------------|
| **D** | Deterministic First | Data validation, unit tests, schema checks |
| **A** | AI for Ambiguity | Feature engineering, model selection |
| **R** | Review at Boundaries | Evaluation gates before deployment |
| **E** | Escalate on Failure | Retraining triggers, drift detection |

---

## Key Files

| Purpose | File |
|---------|------|
| Agent memory | `HISTORY.md` |
| Feature patterns | `docs/patterns/feature-patterns.md` |
| Prior experiments | `experiments/*.md` |
| API handoff | `docs/api-contract.yaml` |
| Skills (new format) | `skills/*/SKILL.md` |

---

## Skills (AgentSkills.io Format)

All agents have been converted to the AgentSkills.io format. Each skill is located in `skills/{skill-name}/` with:

- `SKILL.md` — Main skill definition with YAML frontmatter and markdown body
- `references/` — Checklists, templates, and guidelines
- `scripts/` — Deterministic scripts (reserved for future use)

| Skill | Type | Path |
|-------|------|------|
| ml-advisor | Advisor | `skills/ml-advisor/SKILL.md` |
| feature-engineer | Doer | `skills/feature-engineer/SKILL.md` |
| model-trainer | Doer | `skills/model-trainer/SKILL.md` |
| evaluator | Gate | `skills/evaluator/SKILL.md` |
| reviewer | Gate | `skills/reviewer/SKILL.md` |

---

*Follows spec-driven AI development methodology.*
