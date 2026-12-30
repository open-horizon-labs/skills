# Code Review Lens

## Steer
- **Intent & fit:** one-sentence goal; serves stated aim/OH outcome?
- **Necessity & scope:** speculative flexibility or unneeded file sprawl?
- **Sufficiency & simplicity:** less code/fewer files/less entanglement possible?
- **Mechanism & reasoning:** causal explanation of fix; failure diagnosable beyond tests?
- **Completeness:** callers, fixtures, docs, persistence, migrations, install paths, verification covered?
- **Boundaries:** reduce what modules must know vs. reshuffling?

## Require
- Name drift: "Aim=X; change addresses Y."
- Reject speculative abstraction.
- Require mechanism + verification of exact path.
