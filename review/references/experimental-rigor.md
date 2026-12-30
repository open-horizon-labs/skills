# Experimental Rigor Lens

Trigger: optimizations, benchmarks, before/after claims, causal attribution.

## Steer
- **Falsifiable thesis:** name mechanism, predicted delta, and disconfirming result before editing.
- **Negative tests:** test what the theory predicts must *not* happen + run control/reversal.
- **Confounders:** isolate one variable under matched conditions (alternating/side-by-side A/B, matched load/warmth/cycle).
- **Benchmark fidelity:** check harness doesn't add/omit dominant work vs. real path.
- **Folk remedies:** reject past tips until re-measured on *this* critical path.
- **Cost/benefit (Knuth 3%, code lifespan):** weigh end-to-end payoff vs. complexity and opportunity cost.
- **End-to-end + guardrails:** verify user-visible outcome and non-regression guardrails, not component metrics alone.

## Require
- Stopping rule pre-edit: "Changing only X moves Z by ≥N, else stop/revert."
- Require control, reversal, or alternating A/B for causality.
- Reject component-only wins until end-to-end path moves.

Sources: https://carlos.bueno.org/optimization/mature-optimization.pdf ; https://muness.com/posts/when-your-trace-is-lying-to-you/
