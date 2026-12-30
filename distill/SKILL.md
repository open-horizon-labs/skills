---
name: distill
description: Human-led curation of accumulated metis and guardrails. Surface patterns across sessions, propose what to promote, compact, or dismiss. Use after multiple sessions, before a new phase, or when search results feel noisy.
---

# /distill

Curate accumulated metis and propose keep/promote/compact/dismiss actions for human approval.

## Trigger
Use: after multiple sessions, pre-phase, noisy `oh_search_context`, repeated `/salvage` themes, end of successful session (use `/distill`, not `/salvage`, when work went well).
Skip: mid-execution.

## Guardrails
- **Human decides:** never auto-promote or auto-delete. A theme is not a guardrail until human approves.
- **Provenance:** link every proposal to source metis IDs or conversation context.
- **Situated metis > generic advice:** foundation-model knowledge lacking local leverage = dismiss/compact candidate.
- **Phase-aware:** surface phase tags in corpus clustering (cross-phase metis misleads).
- **Sparse corpus:** <5 entries → surface as-is; don't manufacture clusters.

## Steer
1. **Scope:** `session` (default, no RNA) or `corpus` (RNA `oh_search_context`, filterable by outcome/phase/recency).
2. **Surface candidates:** co-occurring entries (compact), recurring patterns (promote), contradictions (resolve), stale/generic/over-specific entries (dismiss).
3. **Myth vs. metis check:** reality contact (recurred vs. single vivid incident), tied conditions (when applies vs. misleads), staleness, judgment vs. old fear, honest scope (local/temporary/general). Weak → Keep or Dismiss.
4. **Present for review:** `Keep` | `Promote` (draft guardrail stub with frontmatter `id`, `outcome`, `severity: soft`, `title` for human approval) | `Compact` (merged entry + originals to archive/delete) | `Dismiss`.
5. **Write approved only:** metis → `.oh/metis/<slug>.md`; approved guardrails → `.oh/guardrails/<slug>.md`; offer session-file compaction (keep settled decisions as brief anchors).

## Output

```markdown
## Distill Summary

**Scope:** [session | corpus — filters] | **Reviewed:** [N]

### Proposals
**[Theme]**
- Sources: [IDs/paths] | Suggested: [Keep / Promote / Compact / Dismiss]
- Myth vs. metis: [reality contact, tied conditions, staleness, scope]
- Reason: [one line]
→ Decision: [human]

### Results Written
- [approved file paths]
```

## Session Handoff
Curation pause, not execution; human approval gates all promotions, compactions, and deletions.
