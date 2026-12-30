# Flow & Constraints Lens

Trigger: throughput, latency, queues, bottlenecks, capacity, local vs. global wins.

## Steer
- **Global constraint (ToC):** find system bottleneck first; reject non-constraint wins with small end-to-end ceiling.
- **Transitions > snapshots:** require timestamped state transitions, not point-in-time counts.
- **Tails > means:** inspect p50/p90/p95/p99 + outliers; reject average-only claims.
- **Flow efficiency:** split active work vs. queue/lock/scheduling wait; don't optimize compute when wait dominates.
- **Survivorship:** account for timeouts, errors, and drop-offs.
- **Cohorts > segments:** fixed cohorts for longitudinal trends.
- **SPC:** check baseline variance before reacting to swings.

## Require
- Budget: "Total=X, step=Y → max gain=Y, residual=Z."
- Separate wait from active work before fixing.
- Name non-regression guardrails.

Source: https://muness.com/posts/operational-data-primer/
