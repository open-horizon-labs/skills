---
name: review
description: Check work and detect drift before committing. A second opinion that catches misalignment early. Use at natural pause points, before PRs, or when something feels off.
---

# /review

Check alignment against intent, separate frame collapse from ordinary drift, audit risk retirement, and decide next action.

## Trigger
Use: pre-commit, pre-PR, natural pause points, scope creep, something feels off.
Skip: mid-flow progress.

## Review Lenses (JIT — supplement, never replace core review)
- Code/PRs/plans: [references/code.md](references/code.md)
- Prose/docs/prompts/release notes: [references/writing.md](references/writing.md)
- Tutorials/explanations/onboarding: [references/learning.md](references/learning.md)
- Empirical claims/benchmarks/optimizations/before-after: [references/experimental-rigor.md](references/experimental-rigor.md)

## Steer
1. **Original aim:** state in one sentence (inability to state it = first finding).
2. **Alignment check:** necessary? aligned? sufficient? mechanism clear? risks retired? complete? If RNA MCP available, check `oh_search_context` (`artifact_types: ["guardrail"]`) + `outcome_progress`; record new hard constraints via `oh_record_guardrail_candidate`.
3. **Frame check (before naming drift):**
   - **Frame Collapse** (working story no longer explains evidence/constraints/aim) → route to `/problem-statement`, `/problem-space`, `/aim`, or `/salvage`.
   - Untested model-checkable alternate frame or `non-adversarial check` = `incomplete execution` (not automatic frame collapse) → **Adjust** (`missing/adversarial check`).
   - **Reframe** only when observed evidence already invalidates selected approach or alternate frame `better explains the problem`.
4. **Drift types:** `Scope` | `Solution` | `Goal` | `Frame Collapse` (started as → became → impact → route).
5. **Decide:** `Continue` (aligned + risks retired/accepted) | `Adjust` (minor drift, recoverable gap, `missing/adversarial check`) | `Reframe` (frame collapse / invalidation triggered) | `Pause` (unclear aim / human gate) | `Salvage` (significant drift / failed frame).
6. **Needs Human Verification:** flag claims model-on-model review cannot self-check (external observations, unchallenged one-way decisions, human judgment); explain if empty.

## Completion Gate (before "Done")
1. Intent clear? 2. Artifact reviewed? 3. Evidence recorded? 4. Feedback handled/deferred? 5. Declared criteria delivered? 6. Needs Human Verification surfaced? 7. `Risk retirement complete?`
If any fails: halt with `Completion gate: [missing step].`

## Output

```markdown
## Review

**Aim:** [one sentence] | **Status:** [Continue / Adjust / Reframe / Pause / Salvage]

### Alignment Check
- Necessary / Aligned / Sufficient / Mechanism / Complete / Risks retired: [Yes/No + brief]

### Frame Check
[still holds vs. collapsed → route]

### Drift Detected
[type: started as → became → impact → route, or "None"]

### Risk Retirement Review
[each named risk / alternate frame / stop trigger + evidence; untested or non-adversarial check → Adjust; invalidated → Reframe]

### Needs Human Verification
- [claim/decision requiring human check, or why empty]

### Decision & Next Steps
[reasoning + concrete actions]
```

## Session Handoff
If a session file is in use, replace or append `## Review`. Preserve frame check, verification result, risk-retirement review, human-verification needs, and unresolved objections.
