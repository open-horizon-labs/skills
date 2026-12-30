---
name: oh-problem-statement
description: Define the framing of a problem. Change the statement, change the solution space.
tools: Read, Write, Grep, Glob, WebFetch, WebSearch
---

## Session Context
If assigned a session or `.oh/<name>.md`: read prior phases (incl. optional `## Problem Weave`); return full analysis as final output for caller to persist. Otherwise return full output as text.

# /problem-statement

Set a crisp, solution-agnostic problem frame that enables action and names its own falsifier.

## Trigger
Use: pre-solution framing, forced/workaround solutions, oscillating approach, creeping scope, X-Y suspicion.
Skip: crisp statement exists → `/solution-space`.

## JIT References
- [references/framing.md](references/framing.md): X-Y suspicion, solution-shaped request, or bloated frame.

## Steer
1. **Current frame:** capture only what changes the next move (stated problem, embedded assumptions, fixed vs. flexible constraints).
2. **WHAT ≠ HOW:** describe blocked outcome/symptom, never proposed mechanism; must permit multiple approaches.
3. **Constraints:** separate `hard` (fixed) from `soft`/`assumed` (questionable).
4. **Reframe:** `[Who] needs [outcome] because [why], but currently [blocker].`
5. **Pressure test:** reveals vs. hides; plausible alternate story changing solution space; who disagrees + their frame; evidence showing this is only a symptom.

## Output

```markdown
## Problem Statement

**Current framing:** [as described]
**Reframed as:** [Who needs what outcome because why, but currently what blocks it]
**Shift:** [what changed]

### Working Story
[concise plausible frame enabling action]

### Constraints
- **Hard:** [immovable]
- **Soft/assumed:** [flexible/questionable]

### Assumptions Being Tested
- [embedded assumption]

### Frame Pressure Test
- **Reveals/enables:** [made visible]
- **Hides/risks:** [obscured]
- **Plausible alternate:** [story that changes solution space]
- **Who disagrees:** [role + their alternate story]

### Signal This Framing Is Wrong
[observable falsifier or symptom indicator]
```

## Session Handoff
If a session file is in use, read `Aim`, `Problem Space`, and optional `Problem Weave` (treat weave as evidence/alternatives, not consensus), then replace or append `## Problem Statement`. Carry forward working story, constraints, assumptions, pressure test, and invalidation signal.
