# Open Horizons Skills

Use these skills on the work in front of you, including your own last answer. Pick a question that could change what you do. A failed check may be a reason to reconsider the problem, and a working design may impose a constraint nobody asked for. There's no prescribed sequence.

## Try one

From a trusted checkout, load the folders you want with an Agent Skills client. For example, `npx skills add . -a claude-code --skill problem-space` installs a project skill. To try one in OMP without changing your global installation, start `omp --no-skills --skill "$PWD/problem-space"` from the checkout. Keep each card with its `references/` directory.

Invoke a skill directly or let the agent choose from the installed descriptions. Use `/teach-oh` to help an agent recognize the local cues that would make a skill useful. Where a skill has references, its **JIT References** index tells the agent which ones to read for the decision at hand.

## Six ways to work on the problem

| Skill | When you find yourself asking… |
|---|---|
| [aim](aim/SKILL.md) | Could we deliver exactly what was requested and leave someone no better off? |
| [problem-space](problem-space/SKILL.md) | What can change independently? What needs to stay related? Which limits did we introduce ourselves? |
| [problem-statement](problem-statement/SKILL.md) | What else could explain what happened? What would we have to see to change our minds? |
| [solution-space](solution-space/SKILL.md) | What's enough? What else would that let us do without paying for it now? |
| [simulate](simulate/SKILL.md) | What happens when people act on what they can know at the time, then adapt and try again? |
| [execute](execute/SKILL.md) | Where would someone first be able to tell the change worked? |

## Seven ways to work together

| Protocol | When you need… |
|---|---|
| [teach-oh](teach-oh/SKILL.md) | A newcomer to recognize a consequential local choice without someone prescribing a sequence. |
| [problem-weave](problem-weave/SKILL.md) | Independent accounts, including conflicts and dependencies, brought to bear on a shared decision. |
| [dissent](dissent/SKILL.md) | An independent challenge to the favored account, with evidence that could change the choice. |
| [review](review/SKILL.md) | A second opinion about what the actual work allows, rules out or fails to protect. |
| [ship](ship/SKILL.md) | A read-only delivery audit or an explicitly authorized release verified at the destination. |
| [salvage](salvage/SKILL.md) | A fresh start without losing useful evidence or destroying anyone's work. |
| [distill](distill/SKILL.md) | A human decision about which lessons across sessions still belong in project guidance. |

Keep a discovery where it changes a decision. A conversation may be enough. If there's an agreed shared record, have one designated writer update the affected choice in place, keeping the evidence, dissent and reasons to revisit it. With Outcomes, put intent, ownership and commitments on the Strategy & Tactics tree. Link shared dependencies and counterexamples across branches. A proposal doesn't authorize new work, publication or deployment.

## Integrations and upgrades

The original twelve command names still work. `/simulate` is new. If you tried the experimental split, use `problem-space` for `mechanism`, `knowledge`, `discrimination`, `practice` and `vary`; `problem-statement` for `frame`, `experiment` and `learn`; and `solution-space` for `compose`. Check for local changes before retiring earlier copies. Update explicit callers, `projectSkills` and `disabledSkills` rather than installing both versions. A reasoning card can propose an experiment. Use authorized execution for changes.

The optional OMP hook at `hooks-omp/oh-skills-phase.ts` suggests a skill from the current request. It doesn't execute anything or infer progress from previous notes. In `.oh/skills-config.json`, `projectSkills` limits suggestions, `disabledSkills` excludes them and `useAgents: false` prefers skills over installed agents. Remove old `phaseOverrides` and restart OMP after changing settings.

Standalone OMP and Claude agents are generated from these cards. Stage a new directory with `python3 -B scripts/build_agents.py omp /tmp/oh-omp` or `python3 -B scripts/build_agents.py claude /tmp/oh-claude`. See [project installation](teach-oh/references/install.md) before installing anything.

## Maintaining the library

Edit the skill in `<name>/SKILL.md`, its UI entry in `<name>/agents/openai.yaml` and any conditional guidance in `<name>/references/`. Edit the shared practice once in `foundation.md`. Run `python3 -B scripts/validate_skill_contracts.py --sync` to refresh the generated sections.

```sh
python3 -B scripts/validate_skill_contracts.py
python3 -B -m unittest discover -s scripts
bun test ./hooks-omp/tests/oh-skills-phase.test.ts
```

Those checks cover packaging and routing. To find out whether the skills help, give people or agents the same work with and without the library. Freeze what they produce before introducing a change. Try a case that ought to require a different answer and one that shouldn't. Check what each person could actually do with the result. Opening a skill tells you nothing about whether the work improved.

## License

MIT
