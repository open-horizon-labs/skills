# Reality Contact Reference

Trigger: target-environment mismatch, unexpected user behavior, ownership failure, or delivery-path tax.

## Delivery-Path Tax
Audit friction: review queue, merge/branch instability, serial/flaky CI gates, approval bottlenecks, deploy time, rollback readiness, manual steps.

## Post-Ship Reality Check
Shipped = running + reachable + behaviorally verified in target env.
Check: did target users hit the solved problem? did `/execute` characteristics hold? hidden constraints or ownership failures?

## Routing
Do not reopen shipped work unless verification fails. Failed verification / rollback learning → `/salvage`. Broader reality-contact learning → `/aim`, `/problem-space`, guardrail, or metis.
