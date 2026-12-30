---
name: dissent
description: Devil's advocate. Seek contrary evidence before locking in. Use when about to make a significant decision, when confidence is high but stakes are higher, or when people are converging too quickly.
---

# /dissent

Stress-test decisions and their underlying evidence before committing.

## Trigger
Use: one-way doors (architecture, public API, major hires), high confidence + high stakes, premature convergence, defending a position, "obvious" path, or intervention resting on an unchallenged causal explanation, measured bottleneck, or empirical comparison.
Skip: initial option generation / brainstorming.

## Dissent Lenses (JIT — supplement, never replace core process)
- Architecture / public APIs / hard-to-reverse tech: [references/architecture.md](references/architecture.md)
- Narrative / positioning / framing: [references/writing-framing.md](references/writing-framing.md)
- Teaching / onboarding / curriculum: [references/learning.md](references/learning.md)
- Product / ops / workflow / prioritization: [references/product-process.md](references/product-process.md)
- Throughput / latency / queues / bottlenecks / local vs. global wins: [references/flow-and-constraints.md](references/flow-and-constraints.md)
- Traces / dashboards / unexplained residuals / sampling / measurement validity: [references/evidence-quality.md](references/evidence-quality.md)
- Causal claims / optimizations / benchmarks / before-after: [references/experimental-rigor.md](references/experimental-rigor.md)

## Steer
1. **Steel-man:** best charitable version of approach, reasoning, expected outcome.
2. **Contrary evidence:** **challenge the evidence before the conclusion** (sound inference from incomplete/misleading data still fails). Seek disconfirming data, dissenting views, prior failures, inconvenient omissions.
3. **Pre-mortem (≥3 modes):** Functional failure, Adoption failure, Opportunity cost — trace backwards from failure to ignored warning signs + broken assumption.
4. **Hidden assumptions:** user, system, resources, stability — each with `Evidence`, `Risk if Wrong`, `Test`.
5. **Reconstruct story:** still true, weakest assumption, changed situation model, belief shifts, smallest fitting next action.
6. **Decide:** `PROCEED` | `ADJUST` (with concrete changes) | `RECONSIDER` (back to `/solution-space`). Flag ADR/decision note if one-way door.

## Output

```markdown
## Dissent

### Dissent Report
**Decision:** [target] | **Stakes:** [why] | **Confidence before:** [H/M/L]

### Steel-Man Position
[strongest case]

### Contrary Evidence
1. [point]

### Pre-Mortem Scenarios
1. **Functional:** [path]
2. **Adoption:** [path]
3. **Opportunity cost:** [path]

### Hidden Assumptions
| Assumption | Evidence | Risk if Wrong | Test |
|---|---|---|---|
| [item] | [basis] | [impact] | [validation] |

### Reconstructed Story
- **Still true:** [survived]
- **Weakest assumption:** [highest risk]
- **Changed model / beliefs:** [updates]
- **Next action:** [smallest move]

### Decision
**Recommendation:** [PROCEED / ADJUST / RECONSIDER] | **Confidence after:** [H/M/L]
**Reasoning / Adjustments:** [why + changes if ADJUST]
**Follow-up artifact:** [ADR path / decision note / none]
```

## Session Handoff
If a session file is in use, replace or append `## Dissent`. Preserve recommendation, reasoning, assumptions tested, and follow-up artifact path.
