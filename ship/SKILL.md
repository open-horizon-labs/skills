---
name: ship
description: Audit a stalled delivery path or carry an explicitly authorized release to a named target and verify it there.
---

# /ship

**Audit is read-only.** If the request is to investigate, prepare, check readiness or explain a delay, trace the actual path from revision to recipient using existing evidence. Where did the last attempt stop? Distinguish time waiting for a person from time doing work or repeating it. Identify who can clear the blockage. Don’t trigger builds, retry jobs, merge, tag, publish, deploy or install. If the request is ambiguous, stay here.

**Release only with explicit authority for this artifact, destination and scope.** Check what the proposed action triggers automatically, including downstream publication. Verify the exact revision or package, required review, checks and approvals, and that no unresolved blocker remains. Know how to recognize success and when to stop, who can intervene and how to recover. An irreversible step needs explicit approval of that risk. If a prerequisite is missing or the target has changed, stop before acting and say what’s needed.

Use the established release path within those limits. Confirm the result of each consequential step before advancing. On failure, uncertain state or a stop signal, halt further rollout. Check what already happened before any retry. Follow the authorized recovery plan, verify recovery on the target and alert the responsible person if intervention is needed. Don’t improvise a rollback or bypass a gate.

**What can the intended recipient actually use?** Verify the released version on the named target, reach it through the intended access path and exercise the promised behavior and critical protections there with permitted data. A green pipeline or a working local copy cannot establish this. For [mixed versions or partial delivery](references/reality-contact.md), bound the claim to what you observed.

Tell the user what changed where, the evidence for it and what remains unverified or blocked. If you can’t reach the target, give the operator a specific check and expected result. Distinguish working delivery from evidence that the change helped people.

<!-- Generated from foundation.md; edit the source, not this block. -->
## Shared practice

Treat both your account of the situation and your proposed response as revisable. A sketch can teach you what the problem is before you commit to solving it. What fits here? What else could the same capabilities support? What must stay true when they interact? What would we pay for even if nothing changed? Pursue the question that could change the next decision, not a sequence of exercises.

Leave the next person able to act on what changed. If a shared record is in use, its designated writer updates the affected claim, decision or relationship where it lives, with the evidence and any condition that would reopen it. Keep disagreement visible. Otherwise return the useful change directly. No phase report or new file is required.
<!-- End shared practice. -->
