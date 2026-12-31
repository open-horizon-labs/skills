# Optional project integration

Use this only when the user wants project-level help. A single installed skill already works without a hook, phase state, agents, or an alignment service.

Start with a trusted checkout of `open-horizon-labs/skills` at the revision the user selected. If only this card is present, obtain that checkout or provide the instructions instead of guessing a download URL. Review the scripts before running them.

For specialized agents, from the checkout run `python3 -B scripts/build_agents.py omp NEW_DIRECTORY` or `python3 -B scripts/build_agents.py claude NEW_DIRECTORY`. Choose a new staging directory, **not** an active configuration directory. Each `oh-<name>.md` carries its practice; keep the corresponding `references/` paths alongside it. The destination for approved files is `.omp/agents/` or `.claude/agents/` in the target project.

For optional OMP suggestions, use `hooks-omp/oh-skills-phase.ts` in the checkout. Install that file alone under `.omp/hooks/`. It can suggest a relevant entry from the current request, not authorize work. To limit suggestions use `projectSkills` or `disabledSkills` (lists of current names) in `.oh/skills-config.json`. Set `useAgents` to false to prefer skills. The hook does not infer completion from old session files.

Show the exact destinations, conflicts and proposed changes before writing. Preserve local changes. On upgrade, identify retired phase agents and old configuration keys with the owner rather than silently deleting them. After approval, install just the agreed files and verify that the intended agent or skill can be discovered in a new session. Report anything not yet observed.
