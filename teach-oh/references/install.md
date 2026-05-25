# Teach-OH Install Reference

Load only after AGENTS.md context is drafted and the user wants optional OMP or Claude Code integration.

## OMP Phase-Aware Hook

Offer only if OMP is detected (`.omp/` exists or `omp` is on PATH).

Ask:
> "Install the phase-aware skills hook? It reads `.oh/` session files and suggests the right OH skill at the right moment."

If accepted, fetch the canonical hook from:
`https://raw.githubusercontent.com/open-horizon-labs/skills/master/hooks-omp/oh-skills-phase.ts`

Write it to `.omp/hooks/oh-skills-phase.ts`.

Do not fabricate or rewrite the hook.

## OMP Phase Agents

Offer only after the hook step if OMP is detected.

Fetch canonical files from:
`https://raw.githubusercontent.com/open-horizon-labs/skills/master/agents-omp/`

Files:
- `oh-aim.md`
- `oh-problem-space.md`
- `oh-problem-statement.md`
- `oh-solution-space.md`
- `oh-execute.md`
- `oh-ship.md`

Reference files required by those agents:
- `references/framing.md`
- `references/depth.md`
- `references/drift-boundaries.md`
- `references/reality-contact.md`

Write agent files to `.omp/agents/`. Also fetch the required `references/` files from `agents-omp/references/` into `.omp/agents/references/`.

## Claude Code Phase Agents

Offer only if Claude Code is detected.

Fetch canonical files from:
`https://raw.githubusercontent.com/open-horizon-labs/skills/master/agents-claude/`

Write to `.claude/agents/`.

Also fetch the same `references/` files from `agents-claude/references/` into `.claude/agents/references/`.

Pre-packaged Claude Code agents already include MCP preambles. Do not append custom preambles.
