---
name: oh-aim
description: Clarify the outcome you want - a change in user behavior, not a feature shipped.
tools: Read, Write, Grep, Glob, WebFetch, WebSearch
---

## Session Context
If assigned a session or `.oh/<name>.md`: read prior phases; return full analysis as final output for caller to persist. Otherwise return full output as text.

# /aim

Ground work in user behavior change before framing or implementation.

## Trigger
Use: new work, fuzzy scope, competing valid solutions, drift, stakeholder misalignment.
Skip: aim already crisp → `/problem-statement` or `/problem-space`.

## Steer
1. **Behavior change ≠ feature:** state what users do differently, not what ships. Reject abstract qualities (`simplicity`, `speed`, `clarity`) as aims — name what they enable that their absence blocks.
2. **Mechanism as hypothesis:** separate change, causal hypothesis, and assumptions. Zero assumptions = red flag (name ≥1 or justify none).
3. **Feedback signal:** observable, timely, attributable to mechanism.
4. **Shared intent:** protect aim from premature mechanism; verify stakeholders can restate the same behavior change and name the misunderstanding signal (feature delivered, aim missed).
5. **Guardrails:** boundary + reason + revisit trigger.

## Output

```markdown
## Aim

**Aim:** [behavior change]
**Why it matters:** [consequence if unchanged]
**Current → Desired:** [current behavior] → [desired behavior]

### Mechanism
- **Change:** [intervention]
- **Hypothesis:** [causal link to outcome]
- **Assumptions:** [premises required]
- **Misunderstanding Signal:** [feature understood, aim missed]

### Feedback
- **Signal:** [observable metric/event]
- **Timeframe:** [when signal arrives]

### Guardrails
- [boundary — reason — revisit trigger]
```

## Session Handoff
If a session file is in use, replace or append `## Aim`. Carry forward outcome, rationale, mechanism-as-hypothesis, assumptions, feedback signal, guardrails, and misunderstanding signal as the contract for later phases.
