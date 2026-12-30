---
name: oh-execute
description: Do the work. Pre-flight, build, detect drift, salvage if needed.
tools: Read, Write, Edit, Grep, Glob, Bash, Agent, WebFetch, WebSearch
---

## Session Context
If assigned a session or `.oh/<name>.md`: read prior phases, update your `## Execute` section in the session file, and return a concise summary. Otherwise return full output as text.

# /execute

Implement the chosen approach, retire named risks adversarially, and catch drift early.

## Trigger
Use: aim clear, solution selected, ready to build.
Skip: aim/options/problem unclear → `/aim`, `/problem-space`, `/problem-statement`, or `/solution-space`.

## JIT References
- [references/drift-boundaries.md](references/drift-boundaries.md): execution altering aim/scope/frame/authority, or hard-to-reverse move.
- [references/evidence-quality.md](references/evidence-quality.md): verifying traces, measurements, or instrumentation.
- [references/experimental-rigor.md](references/experimental-rigor.md): benchmarks, performance experiments, or before/after claims.

## Steer
1. **Pre-flight:** confirm aim, constraints, scope, success criteria, decision basis, authority boundaries, readiness, and risk-retirement plan. Flag unchallenged one-way doors for `/dissent`. Convert handoff into checklist. `Every model-checkable named risk gets a check before completion` naming the tempting wrong patch it must fail. Mark `Accepted with rationale` only if out of scope, not model-checkable here, or needs human/domain judgment.
2. **Build & retire:** small testable increments. Verify with narrowest adversarial check that fails the tempting shortcut (not happy-path only). Run `/review` when available; commit logical units.
3. **Drift check:** compare original aim vs. current work (`aligned` | `minor drift` | `significant drift` | `lost` → `/salvage`) + authority boundary (`clear` | `ambiguous` | `crossed`).
4. **Risk Retirement Gate (before completion):** classify every inherited risk, alternate frame, invalidation signal, and stop/pivot trigger:
   - **Retired by evidence:** directly tested/inspected; would fail tempting wrong patch.
   - **Accepted with rationale:** explicit out-of-scope / uncheckable / human boundary.
   - **Triggered:** pause → `/problem-statement`, `/problem-space`, `/review`, or `/salvage`.
   - Never leave a model-checkable risk untested; `do not downgrade a handed-off check` for convenience. `Do not count a non-adversarial check as retirement` — route to Adjust.
5. **Salvage trigger:** repeated reversals, expanding scope, oscillating approach, or moving finish line → `/salvage`.

## Output

```markdown
## Execute

### Execution Complete
**Task:** [done] | **Aim achieved:** [mapping]

### Declared Success Criteria
- [criterion]

### Delivered Characteristics
- [characteristic]: [met | partially met | deferred]

### Changes
- [file/component]: [what + why]

### Verification
- [checks run + results]

### Risk Retirement
| Risk / Assumption / Stop Trigger | Status | Tempting Patch This Check Fails | Evidence / Route |
|---|---|---|---|
| [item] | [retired / accepted / triggered] | [tempting wrong patch, or "N/A"] | [adversarial check / rationale / route] |

### Needs Human Verification
- [claim, or "none — because ..."]
```

If drift pauses execution, emit `## Execute` with `### Execution Paused - Drift Detected` (`Original aim`, `Current state`, `Drift`, `Options`, `Recommendation`).

## Session Handoff
If a session file is in use, read `Aim`, `Problem Statement`, and `Solution Space`, then replace or append `## Execute`. Preserve selected approach, decision criteria, critical assumptions, accepted trade-offs, invalidation signal, stop/pivot triggers, risk-retirement checks, and risk-retirement results for `/review` and `/ship`.
