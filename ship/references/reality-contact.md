# When delivery and observed behavior disagree

Trace the recipient's normal route (cohort, channel, launch target, flag state) to the serving revision; a version outside the rollout may be correct. Don't restart a session to settle an audit.

When the revision matches, isolate stale state, caches, old clients or incomplete migrations via an approved origin check; a privileged probe bypassing the failing route proves nothing about it, and don't collect user content. Before retry or rollback, determine what persisted or escaped externally. Replacing a binary undoes neither. On uncertain state, stop and hand the recovery owner the revision, scope and run IDs without improvising recovery.
