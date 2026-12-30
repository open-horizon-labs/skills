# Architecture Lens

## Steer
- **Simple vs. easy:** separate lower coupling from familiarity/speed.
- **Entanglement:** name newly coupled concerns and what future change hardens.
- **Boundaries:** reduce what modules must know vs. relocating complexity behind names.
- **Local reasoning:** failure diagnosable without relying on CI/tests/tribal convention?
- **One-way door:** flag irreversible API/schema/topology commitments for ADR.

## Require
- State coupling directly: "Couples X to Y → Z hardens."
- If proceeding/adjusting on a one-way door, propose ADR at `docs/adr/NNNN-<decision-slug>.md`.
