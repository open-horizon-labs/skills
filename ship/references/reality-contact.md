# When the release job succeeded but the user still sees the old behavior

Start with the narrowest discrepancy. Can you tie a failing request to the version that served it, or a running process to the installed package? Prefer existing logs, release identifiers and approved diagnostics. Avoid collecting user content.

**A service rolled out in waves.** A health check may hit a new replica while the user’s region still routes to an old pool. Compare the intended cohort with the serving version and flag state for that route. Success in a canary says nothing about the rest of the fleet. A previous version outside the cohort may be exactly right.

**A package is published but the application hasn’t changed.** Compare the registry channel and pinned version with the package the launcher actually resolves. A shell and a desktop shortcut may start different copies. Check the running version, not just the file on disk. Don’t restart someone’s session to settle the question.

**The new version is serving but the result is stale.** Compare the normal path with an approved origin observation. A cache hit, an old client bundle or a delayed data migration can hide a successful rollout. A privileged probe that bypasses the cache or permission boundary is diagnostic evidence only.

Before retrying or reverting, establish whether a partial attempt changed durable data or emitted external effects. Replacing a binary won’t undo a migration or recall a notification. If state is unclear, preserve the last known revision, affected scope and relevant run identifiers for the recovery owner.
