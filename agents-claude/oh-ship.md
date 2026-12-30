---
name: oh-ship
description: Deliver code to users. Optimize the path from merged code to working install.
tools: Read, Write, Edit, Grep, Glob, Bash
---

## Session Context
If assigned a session or `.oh/<name>.md`: read prior phases, update your `## Ship` section in the session file, and return a concise summary. Otherwise return full output as text.

# /ship

Move verified work from repo to working user install; surface delivery-path tax and reality contact.

## Trigger
Use: execution complete, verified, reviewed — ready to deliver (or standalone audit of a stalled delivery pipeline without deploying).
Skip: still building.

## JIT References
- [references/reality-contact.md](references/reality-contact.md): target-environment mismatch, unexpected user behavior, ownership failure, or delivery-path tax.

## Steer
1. **Delivery path & tax:** map concrete stages + owners (`local → PR/review → merge → CI/CD → staging/prod → user install`); name bottlenecks (review queue, branch instability, serial/flaky CI, approvals, deploy duration, rollback gaps, manual steps).
2. **Execute ship:** trigger/monitor CI pipeline or run ordered deploy steps; confirm each stage before advancing.
3. **Post-ship verification:** deployment ≠ done. Verify running, working, reachable, `/execute` promised characteristics, and frame match (ad-hoc target checks fine).
4. **Route learning:** do not reopen shipped work unless verification fails. Failed verification / rollback → `/salvage`. Broader reality-contact learning → `/aim`, `/problem-space`, guardrail, or metis.

## Output

```markdown
## Ship

### Ship Report
**Shipped:** [artifact] | **Target:** [env] | **Path:** [route]

### Delivery-Path Tax Identified
- [friction]: [cost]

### Ship Actions Taken
1. [action — result]

### Verification
- [x] Deployed | Running | Reachable | User-facing behavior confirmed

### Delivered Characteristics Validation
- [x/ ] [declared criterion from `/execute`]

### Reality Contact Check
- **Frame match:** [matched / partially matched / missed]
- **Different problem / hidden constraints / ownership gaps:** [none or describe]
- **Learning routed to:** [`/salvage` | `/aim` | `/problem-space` | guardrail | metis | none]

### Recommendations
[delivery-path tax reductions]
```

## Session Handoff
If a session file is in use, replace or append `## Ship`. Preserve delivery-path tax, verification status, delivered-characteristic validation, reality-contact result, and learning route.
