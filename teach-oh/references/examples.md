# Same evidence, different project norms

The release guide says to support the previous client. Recent changes still handle a much older payload. The compatibility test confirms that it works, but not why it matters.

Instead of asking which clients the project supports, show the tension: “The release guide covers the previous client, but the importer still accepts v1. If v1 support blocks a validation fix, what would we risk by dropping it?”

**If field crews upload after months offline**, the installed client version doesn’t tell you the age of queued data. The owner might want this guidance: “Keep queued v1 observations importable even after clients upgrade. Before removing the reader, have field operations confirm the last offline queue has drained.” Link to the owner’s decision and the queued-upload test.

**If v1 appears only in an obsolete fixture**, the owner may confirm that the release guide is authoritative. No new rule is needed. Flag the misleading fixture separately; the conversation didn’t authorize changing it.

**If a current decision already explains the exception**, skip the question. A link from the release guide may be more useful than another account of the policy.
