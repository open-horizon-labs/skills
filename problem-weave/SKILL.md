---
name: problem-weave
description: Map a cross-layer problem with independent problem statements and Strategy & Tactics trees, then interweave overlap, opposition, dependencies, and gaps. Use when one frame hides distinct work across users, systems, teams, or explanations. Routes durable artifacts to $record and selected tactics to /oh-plan.
---

# /problem-weave

Decompose cross-layer problems via independent framing passes into recursive S&T trees, then synthesize while keeping disagreement visible.

## Trigger
Use: problem spans distinct layers (user, workflow, org, tech, evidence); roles pull in opposite directions; single `/problem-statement` blurs/expands; user asks for multi-agent S&T trees, overlap, or opposition.
Skip: single-layer crisp problem → `/problem-statement`. Layers/constraints unknown → `/problem-space` first.

## Preconditions & Guardrails
- `## Aim` required; if missing, route to `/aim` (never invent). Do not let one proposed solution become the shared frame.
- Never merge unlike objectives over shared nouns; never relabel disagreement as consensus; never proceed to solution selection while material framing conflict is hidden; never turn tactics into implementation specs.
- Do not overwrite `## Aim`, `## Problem Space`, or `## Problem Statement` unless asked.

## S&T Invariants
- Recursive hierarchy of **steps** (`parent_step`, `depth`), never a flat list:
  - **S (Strategy):** what/why outcome.
  - **T (Tactic):** how to advance S (may elaborate into lower-level S).
  - **N (Necessity):** why T is indispensable to S.
  - **PA (Parallel assumption):** why T is credible vs. alternatives now.
  - **Su (Sufficiency):** collective coverage claim over a named **sibling set** (`all required` / `alternatives` / `conditional`) + known gap; never row-local.
  - **Disposition:** `candidate` | `selected` | `rejected` | `deferred` (only `/solution-space` selects). Selected branches require `Owner` + `Review trigger`.
- Lazy expansion: expand only branches whose absence, uncertainty, or opposition changes the current decision; defer the rest explicitly.

## Process

### 1. Common Contract & Layers
Carry forward `## Aim` (+ `## Problem Space` if present): symptom, shared objective, constraints/evidence quality, non-goals.
Pick 3–6 decision-changing lenses (independent views, not hierarchy levels — e.g., user/outcome, workflow/ops, org/coordination, system/technical, evidence/measurement). State why each matters and what it must not assume about others. Only 1 lens → `/problem-statement`.

### 2. Independent Framing Passes
Spawn 1 sub-agent per layer in parallel with only common contract + its lens (no cross-reading; children do not write session file). If sequential, mark independence limited. Each returns:
- Solution-agnostic problem statement (`Who needs outcome because why, blocked by what`).
- Recursive S&T steps: `ID`, `Parent step`, `Depth`, `S`, `T`, `Disposition` (`candidate` unless evidence rejects/defers), `N`, `PA`, `Sufficiency group`, `Owner`, `Review trigger`, `Evidence` (`observed`/`inferred`/`assumed`), `Invalidation signal`.
- Named `### Sufficiency Groups`: parent strategy, child step IDs, mode, coverage claim, known gap/deferred branch.
- Constraints/assumptions, disagreements/missing branches.

### 3. Normalize & Interweave
Normalize to canonical steps preserving provenance (`layer`, `agent`, `evidence`, original wording). Flag/reject bare adjectives, untestable outcomes, disguised implementation, or orphan tactics without silently repairing.
Compare by meaning/causal role, not words:
- **Overlap:** merge w/ provenance ONLY if keeping separate wouldn't change actions.
- **Complement:** link; test collective sufficiency.
- **Dependency:** draw + name assumption.
- **Opposition:** preserve both; classify (`trade-off` | `sequence` | `scope` | `evidence dispute`); name decision/check + owner.
- **Gap:** add missing-branch question (never invent tactic).
- **Contradiction:** keep both claims + evidence status + deciding check.

### 4. Synthesize & Wiring Follow-up
Choose a **recommended working frame** only if it preserves shared core and keeps major opposition visible; retain alternate frames that change solution space.

When >1 durable artifact emerges, populate `### Wiring Follow-up` (never auto-write external records/issues):
- Offer `$record` by type (`outcome`, `objective`/`capability` under canonical parent outcome, `signal`, `guardrail`, `metis`) retaining S&T lineage (`step ID`, `Parent step`, `Sufficiency group`, `Owner`, `Review trigger`). Orphan objective/capability stays `candidate` until parent outcome exists.
- Gate `/oh-plan <session>`: suggest ONLY after `/solution-space` marks S&T step IDs `selected`, and ONLY for selected tactics (unless user explicitly requests discovery issues). Retain parent objective/step, sufficiency group, acceptance signal, dependencies, and trade-offs.

## Output

```markdown
## Problem Weave

**Current frame:** [shared symptom/request]
**Layers:** [lenses + why]
**Independence:** [parallel/sequential + limits]
**Status:** [candidate frames / ready for selection / unresolved]
**Inputs:** [Aim / Problem Space anchors]

### Shared Core
[multi-layer consensus, or explicitly flag single-layer]

### Distinct Problem Statements
1. **[Layer]:** [Who] needs [outcome] because [why], currently blocked by [blocker].

### Interwoven S&T Steps
| ID | Parent step | Depth | Layer | S (what/why) | T (how) | Disposition | N | PA | Owner | Review trigger | Evidence | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [id] | [root/id] | [n] | [layer] | [obj] | [move] | [candidate/selected/rejected/deferred] | [why needed] | [why credible] | [role] | [trigger] | [status] | [relations] |

### Sufficiency Groups
| Group | Parent strategy | Child steps | Mode | Coverage claim | Gap / deferred |
|---|---|---|---|---|---|
| [id] | [root/step] | [ids] | [all required/alternatives/conditional] | [why enough now] | [gap] |

### Overlap & Complement
- [links / merged provenance]

### Opposition & Uncertainty
- **Tension:** [branches] | **Type:** [trade-off/sequence/scope/evidence dispute] | **Check/Decision:** [needed] | **Owner:** [role]

### Recommended Working Frame
[solution-agnostic frame preserving major opposition]

### Alternate Frames Worth Keeping
- [frame → solution-space impact]

### Evidence & Invalidation
- **Need to learn:** [claim/check]
- **Invalidated if:** [observable falsifier]

### Ready for Next Phase?
[yes/no] — [route + reason]

### Next Route
[single bounded decision, check, or alignment step]

### Wiring Follow-up
**Offer:** [record now / defer] | **Plan gate:** [after `/solution-space`, run `/oh-plan <session>` / not ready]

| ID | Type | Artifact | S&T step | Parent step | Disposition | Owner | Record route | Planning route |
|---|---|---|---|---|---|---|---|---|
| [id] | [outcome/objective/capability/signal/guardrail/metis] | [statement] | [id] | [root/id] | [candidate/selected/rejected/deferred] | [role] | [$record type slug / candidate] | [issue/epic candidate or defer] |
```

## Gate Before Handoff
Verify: every tactic has parent S, N, PA (or explicit `unknown`); non-root steps carry `parent_step`+`depth`; every parent S has a collective sufficiency group; candidate tactics stay unplanned until `/solution-space` selects; selected branches have `Owner`+`Review trigger`; opposition unmerged; missing evidence ≠ disagreement ≠ missing branch; self-contained without raw child transcripts; all durable artifacts mapped to `$record` or marked `candidate`.

## Session Handoff
If a session file is in use, replace or append `## Problem Weave` only. Carry forward frames, recursive steps, sufficiency groups, dispositions, owners, review triggers, provenance, relations, evidence needs, invalidation signals, and wiring table.
