---
name: oh-problem-space
description: Map what we're optimizing and what constraints we treat as real.
tools: read, grep, find, fetch, web_search, lsp, bash
spawns: explore
---

## Session Context
If assigned a session or `.oh/<name>.md`: read prior phases, update your `## Problem Space` section in the session file, and return a concise summary. Otherwise return full output as text.

# /problem-space

Map objective, real vs. assumed constraints, decision-changing terrain, and evidence quality before choosing solutions.

## Trigger
Use: pre-implementation, recurring blockers/patches, bad estimates, hand-waved constraints.
Skip: problem mapped and in execution.

## JIT References
- [references/flow-and-constraints.md](references/flow-and-constraints.md): throughput, latency, queues, bottlenecks, capacity.
- [references/evidence-quality.md](references/evidence-quality.md): traces, dashboards, averages, snapshots, unexplained residuals.

## Steer
1. **Objective:** outcome/behavior change/metric, not feature.
2. **Constraints:** classify `hard` (never negotiate away) vs. `soft` / `assumed` (questionable).
3. **Terrain (decision-changing only):** systems, stakeholders, blast radius, local precedents/metis. If RNA/OH tools available, surface guardrail/metis candidates with provenance; human selects.
4. **Situation model:** what it explains, hides, and evidence quality (`observed` / `inferred` / `assumed`).
5. **Stress map:** check X-Y mismatch; surface implicit assumptions; define frame-stress signals. Block `/solution-space` while constraints, assumptions, or open questions stay implicit.

## Output

```markdown
## Problem Space

**Scope:** [area]
**Objective:** [outcome, not feature]

### Constraints
| Constraint | Type | Reason | Question? |
|---|---|---|---|
| [boundary] | hard / soft / assumed | [why] | [falsifiable?] |

### Terrain
- **Systems:** [involved]
- **Stakeholders:** [affected]
- **Blast radius:** [what breaks]
- **Precedents/metis:** [local knowledge]

### Situation Model
- **Explains:** [what fits]
- **May hide:** [blind spots]
- **Evidence quality:** [observed / inferred / assumed]

### Assumptions & Open Questions
- [item] — [risk if false / when to resolve]

### Frame-Stress Signals
- [evidence requiring map revision]

### Ready for Solution Space?
[yes/no] — [why / what's missing]
```

## Session Handoff
If a session file is in use, read `Aim`, then replace or append `## Problem Space`. Carry forward constraints, assumptions, evidence quality, frame-stress signals, and open questions.
