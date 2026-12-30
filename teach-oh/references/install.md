# Teach-OH Install Reference

Trigger: AGENTS.md drafted + user wants optional OMP or Claude Code hooks/agents.

Pin `<ref>` to release tag or commit SHA (never floating `master`). Verify published checksums before installing. Do not fabricate/rewrite canonical files.

## OMP Hook (if `.omp/` or `omp` on PATH)
Ask before installing. Fetch:
`https://raw.githubusercontent.com/open-horizon-labs/skills/<ref>/hooks-omp/oh-skills-phase.ts` → `.omp/hooks/oh-skills-phase.ts`

## OMP Phase Agents (after hook, if OMP detected)
Fetch from `https://raw.githubusercontent.com/open-horizon-labs/skills/<ref>/agents-omp/` → `.omp/agents/`:
- `oh-aim.md`, `oh-problem-space.md`, `oh-problem-weave.md` (optional), `oh-problem-statement.md`, `oh-solution-space.md`, `oh-execute.md`, `oh-ship.md`

Fetch `agents-omp/references/` → `.omp/agents/references/`:
- `references/framing.md`
- `references/depth.md`
- `references/drift-boundaries.md`
- `references/reality-contact.md`
- `references/flow-and-constraints.md`
- `references/evidence-quality.md`
- `references/experimental-rigor.md`

## Claude Code Phase Agents (if Claude Code detected)
Fetch `agents-claude/` → `.claude/agents/` and `agents-claude/references/` → `.claude/agents/references/` (same agent + reference list). Pre-packaged Claude agents include MCP preambles; do not append custom preambles.
