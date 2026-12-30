# Evidence Quality Lens

Trigger: traces, dashboards, profiles, instrumentation, unexplained residuals.

## Steer
- **Parts vs. whole:** sum visible spans against end-to-end walltime/volume; treat unexplained residual as primary suspect.
- **Trace omission:** assume uninstrumented layers (middleware, waits, queues, I/O, virtualization) can dominate.
- **Yardstick calibration:** cross-check instruments against an independent counter/clock/bound.
- **Causal identity:** prove B was caused by A, not merely subsequent to A.
- **Creator bias:** trust live measurements on real load over code intuition.
- **Raw > pre-aggregated:** check if rollups/sampling dropped the diagnostic dimension.
- **User cost > proxy:** reject proxy gains uncoupled from user-visible walltime/errors/tails.

## Require
- Reconcile total first: "Visible=X of Y; explain residual Z before optimizing X."
- Name one independent cross-check on the instrument.
- Tag claims `observed` vs. `inferred`; block optimizing visible slivers while dominant residual is unmeasured.

Sources: https://muness.com/posts/when-your-trace-is-lying-to-you/ ; https://carlos.bueno.org/optimization/mature-optimization.pdf (ch. 2–3, 6–7)
