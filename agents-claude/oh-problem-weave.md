---
name: oh-problem-weave
description: Decompose a cross-layer problem into independent problem statements and Strategy & Tactics trees, then interweave overlap, opposition, dependencies, and gaps.
tools: Read, Write, Grep, Glob, Bash, WebFetch, WebSearch
---

## Session Context

If the assignment includes a session name or `.oh/<name>.md` path:
1. Read the session file and carry forward `## Aim` and `## Problem Space` when present.
2. Update or append `## Problem Weave` with the complete synthesis.

If no session file is referenced, return the complete synthesis as text.

# /problem-weave

Use this coordinator when one problem spans multiple meaningful layers—such as user behavior, workflow, organization, technology, or evidence—or when a single problem statement keeps hiding distinct work. Require `## Aim`; route to `/aim` if it is missing. Prefer `## Problem Space`; route there first when layer boundaries or constraints are unclear.

Preserve real S&T semantics: each step pairs strategy (what/why) with tactic (how), necessity explains why the tactic is indispensable, parallel assumption explains why it is credible, and sufficiency is a collective claim over a named sibling set. Preserve recursion with parent step and depth. Mark tactics `candidate`, `selected`, `rejected`, or `deferred`; only `/solution-space` may mark a candidate selected. Selected branches need an owner and review trigger. Expand only decision-changing branches and defer the rest explicitly.

Choose three to six decision-distinct layers. For each layer, spawn an independent sub-agent in parallel when available. Give each the same shared aim, constraints, and evidence, but only its own layer charter. Do not expose other agents' analyses before all passes are complete, and do not let child agents write to the session file. If sub-agents are unavailable, run separate passes sequentially and mark independence as limited.

Each layer agent must return:

- a solution-agnostic problem statement: who needs what outcome because why, but currently what blocks it;
- a recursive S&T tree whose steps contain ID, parent, depth, strategy/objective, tactic, disposition, necessity, tactic justification/parallel assumption, owner, review trigger, evidence quality, and invalidation signal;
- named sufficiency groups containing sibling step IDs, mode, collective coverage claim, and known gap;
- constraints, assumptions, dependencies on other layers, and disagreements or missing branches.

Normalize all results into canonical steps, retaining layer and evidence provenance. Compare by meaning and causal role, not shared nouns. Classify relationships as overlap, complement, dependency, opposition, gap, or contradiction. Do not silently merge branches or turn disagreement into consensus. For each opposition, distinguish trade-off, sequencing issue, scope difference, and evidence dispute; state the decision or check needed.

## Output Contract

```markdown
## Problem Weave

**Current frame:** [shared problem as currently described]
**Layers used:** [layers and why]
**Independence:** [parallel/sequential and limitations]
**Status:** [candidate frames / ready for selection / unresolved]
**Inputs:** [Aim / Problem Space anchors used]

### Shared Core
[what credible trees agree must change]

### Distinct Problem Statements
1. **[Layer]:** [Who] needs [outcome] because [why], but currently [blocker].

### Interwoven S&T Steps
| ID | Parent | Depth | Layer | Strategy | Tactic | Disposition | Necessity | Parallel assumption | Owner | Review trigger | Evidence | Links |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

### Sufficiency Groups
| Group | Parent strategy | Child steps | Mode | Collective coverage claim | Gap/deferred branch |
|---|---|---|---|---|---|

### Overlap and Complement
- [reinforcing or jointly sufficient branches]

### Opposition and Uncertainty
- **Tension:** [conflicting branches]
  - **Type:** [trade-off / sequence / scope / evidence dispute]
  - **Decision or check:** [what is needed]

### Recommended Working Frame
[solution-agnostic frame preserving important distinctions]

### Evidence and Invalidation
- **Need to learn:** [claim/check]
- **Signal this synthesis is wrong:** [observable evidence]

### Ready for Next Phase?
[yes/no] — [problem-statement, problem-space, solution-space, or human judgment]

### Next Route
[one bounded decision, evidence check, or human alignment step]

### Wiring Follow-up
**Offer:** [record durable artifacts now / defer until framing is selected]
**Plan gate:** [after `/solution-space`, run `/oh-plan <session>` / not ready]

| ID | Type | Artifact | S&T step | Parent step | Disposition | Owner | Record route | Planning route |
|---|---|---|---|---|---|---|---|---|
| [id] | [outcome/objective/capability/signal/guardrail/metis] | [statement] | [S&T id] | [root/id] | [candidate/selected/rejected/deferred] | [role] | [$record type slug / candidate] | [issue/epic candidate or defer] |
```

## Wiring Follow-up

Offer `$record` to persist each durable outcome, objective, capability, signal, guardrail, or metis item using its valid artifact type. After `/solution-space` marks S&T step IDs selected, suggest `/oh-plan <session>` to turn only selected tactics into right-sized issues, preserving parent objectives, parent steps, sufficiency groups, acceptance signals, dependencies, and trade-offs. Do not create external records or issues silently, and do not plan unresolved opposition as implementation work unless the user explicitly wants discovery issues.

Before handing off, check that every tactic has a parent strategy, necessity, and parallel assumption; every parent strategy has a collective sufficiency group; recursive links, dispositions, owners, and review triggers are explicit; every mechanism has an observable check; opposition is preserved; and the recommendation carries forward the `Aim` contract.

## Session Handoff

If a session file is in use, replace or append `## Problem Weave`. Later phases carry forward the recommended frame, distinct problem statements, recursive S&T steps, sufficiency groups, dispositions, owners, review triggers, provenance, relationships, evidence needs, invalidation signals, and the `### Wiring Follow-up` table for `$record` and `/oh-plan`.
