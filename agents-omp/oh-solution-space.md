---
name: oh-solution-space
description: Explore candidate solutions before committing.
tools: read, grep, find, fetch, web_search, lsp, bash
spawns: explore
---

## Session Context
If assigned a session or `.oh/<name>.md`: read prior phases, update your `## Solution Space` section in the session file, and return a concise summary. Otherwise return full output as text.

# /solution-space

Compare materially different approaches and build an adversarial risk-retirement plan before committing.

## Trigger
Use: problem framed with >1 viable approach; pre-code; accumulating patches/flags; attachment to first idea.
Skip: frame unclear → `/problem-statement`.

## JIT References
- [references/depth.md](references/depth.md): high-stakes choice, overly similar candidates, or overconfident recommendation.

## Steer
1. **Confirm frame:** state problem, binding constraint, working story, success signal. Unclear → return to `/problem-statement`. If `## Problem Weave` exists, treat its candidate S&T steps/sufficiency groups as hypotheses and retain their IDs.
2. **Generate 3–4 candidates:** include obvious option, status quo (if real), and ≥1 altitude shift (`Band-Aid` / `Local Optimum` / `Reframe` / `Redesign`).
3. **Prune on decision-changing deltas only:** declare criteria, critical assumptions, and eliminators first. For each candidate: solves problem, assumed frame, main cost, second-order effect/optionality.
4. **Interpretive variety:** verify options aren't one frame in costumes (which assumes frame, which tests it, what failure teaches). All same frame → add different-frame candidate or return to `/problem-statement`.
5. **Risk Retirement Plan (never defer to `/execute`):** classify every critical assumption, second-order risk, plausible alternate frame, and stop/pivot trigger:
   - **Retired by evidence:** requires an `adversarial check` naming the tempting wrong patch or local maximum it must fail. If the check also passes the tempting patch, strengthen it or return to `/problem-statement`.
   - **Accepted with rationale:** out of scope, not model-checkable here, or requires human/domain judgment.
   - **Triggered:** invalidates selected approach → route back.
   - No credible evidence path for a critical assumption → return to `/problem-statement`.
6. **Recommend & map S&T:** pick lowest plausible option. One-way door (architecture, public API, data model, external commitment) → `/dissent` before `/execute`. If Problem Weave exists: mark required S&T step IDs `selected`, disproven `rejected`, unneeded-plausible `deferred`; preserve parent, sufficiency group, owner, review trigger, trade-offs; flag missing parent/sibling sufficiency gaps; route only `selected` S&T step IDs to `/oh-plan`.

## Output

```markdown
## Solution Space

### Solution Space Analysis
- **Problem:** [one line]
- **Key Constraint:** [binding]
- **Working Story:** [plausible frame]
- **Success Signal:** [verifiable]
- **Decision Criteria:** [basis]
- **Critical Assumptions:** [premises]

### Candidates Considered
| Option | Level | Approach | Main Trade-off |
|---|---|---|---|
| A | [Band-Aid/Local Optimum/Reframe/Redesign] | [brief] | [cost] |

### Interpretive Variety Check
- **Frames:** [same vs. distinct]
- **Current-frame test:** [option assuming/testing frame]
- **Failure teaches:** [learning + route]

### Risk Retirement Plan
| Risk / Assumption / Alternate Frame | Planned Disposition | Tempting Patch This Must Fail | Required Evidence or Rationale | Stop/Pivot If |
|---|---|---|---|---|
| [uncertainty] | [Retired by evidence / Accepted with rationale / Triggered] | [tempting wrong patch, or "N/A — accepted/triggered"] | [adversarial check / rationale / human call] | [trigger] |

### Recommendation
- **Selected:** Option [X] — [Name] ([Level])
- **Rationale:** [why plausible under constraints]
- **Accepted trade-offs:** [list]

### S&T Selection
| Step ID | Disposition | Parent | Sufficiency group | Why | Owner | Review trigger |
|---|---|---|---|---|---|---|
| [id] | [selected/rejected/deferred] | [root/id] | [group] | [reason] | [role] | [trigger] |

**Selected-step sufficiency:** [why selected set covers strategy, or explicit gap blocking planning]

### Execution Handoff
- Preserve: [criteria/behaviors]
- Verify via: [checks for `/execute` and `/ship`]
- Decision criteria: [comparison basis]
- Critical assumptions: [premises to monitor]
- Accepted trade-offs: [conscious costs]
- Risk retirement checks: [dispositions + adversarial checks naming tempting patch each must fail]
- Invalidated if: [falsifier]
- Stop/pivot triggers: [pause/escalation/pivot conditions]
- Needs human verification: [uncheckable claims/decisions, or "none"]
```

## Session Handoff
If a session file is in use, read `Aim`, `Problem Statement`, `Problem Space`, and optional `Problem Weave`, then replace or append `## Solution Space`.
- `/execute` reuses selected approach, working story, success signal, criteria, assumptions, trade-offs, risk-retirement checks, invalidation signal, stop/pivot triggers, and S&T dispositions.
- `/oh-plan` consumes only `selected` S&T step IDs and their lineage.
