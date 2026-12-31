# What survives a restart?

A team wants interrupted imports to resume without duplicating orders. The session has turned into a queue rewrite. A trace shows the payment service accepted a charge before the worker timed out. A replay test passes against a fake service that never accepts a charge on timeout.

**“Retries failed, so replace the queue”** loses the useful discovery. A different queue could still replay the charge. Keep the trace location and the input that reproduced the timeout. The test can exercise retries, but its passing result says nothing about duplicate charges after an ambiguous response.

**“Go back to the last good commit”** confuses a sound decision with a clean checkout. The unfinished change also contains another contributor’s import mapping. Leave both edits in place. Point out where the retry logic and mapping intersect rather than assuming they can be reverted separately.

If this was a sandbox run, a fresh attempt could simulate acceptance followed by a lost reply. If a live order might already have been charged, don’t replay it. The payments owner needs the affected order reference and the unresolved charge status. The same technical discovery calls for a different recovery.
