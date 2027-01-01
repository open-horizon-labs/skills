# Optional project integration

Use only when the user asks for project-level integration; any single installed skill works without hooks, phase state, agents or an alignment service.

Work from a trusted checkout of `open-horizon-labs/skills` at the user-selected revision. If only this card is present, obtain that checkout or give instructions rather than guessing a download URL. Review scripts before running them.

For specialized agents, run `python3 -B scripts/build_agents.py omp NEW_DIRECTORY` or `python3 -B scripts/build_agents.py claude NEW_DIRECTORY` from the checkout into a fresh staging directory, **not** an active config directory. Keep each `oh-<name>.md` alongside its `references/` paths; approved destinations are `.omp/agents/` or `.claude/agents/`.

For optional OMP suggestions, install `hooks-omp/oh-skills-phase.ts` alone under `.omp/hooks/`. It suggests an entry from the current request, and never authorizes work or infers completion from old session files. Limit or steer suggestions in `.oh/skills-config.json` via `projectSkills`, `disabledSkills` (current names), and `useAgents: false` (prefer skills).

Show exact destinations, conflicts and changes before writing, preserving local edits. On upgrade, review retired phase agents and obsolete config keys with the owner rather than silently deleting them. After approval, install only agreed files, verify discovery in a new session, and report anything unobserved.
