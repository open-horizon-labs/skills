# Open Horizons Skills

Use a skill when it could change what you do next. Start with the situation, not a workflow. A rough solution can help you understand the problem long before you decide to build it.

> A team wants a lower price. Would we still choose this supplier if the lead time doubled? In a warehouse with a month's stock, maybe. In a clinic ordering for tomorrow, probably not. Which of our orders are we treating as interchangeable?

That question might change the unit of the decision from *a supplier* to *a particular order*. It doesn't yet justify building a sourcing platform.

## Try a skill

From a checkout of this revision, load the folder you want with an Agent Skills client. For example, `npx skills add . -a claude-code --skill vary` installs a project skill. To try one in OMP without changing your global installation, start `omp --no-skills --skill "$PWD/vary"` from this checkout. Use a clean project or a new session when comparing versions. The checked-in cards already contain the shared practice; they don't require a running service or this repository at runtime.

## Nine operations

| Use | When |
|---|---|
| `/aim` | You might deliver exactly what was asked for without improving anyone's situation. |
| `/frame` | An observation doesn't fit the story, or the request smuggles in a solution. |
| `/vary` | You don't know which differences matter, or which dependencies you created. |
| `/compose` | You need a concrete arrangement that works today without buying every possible future. |
| `/simulate` | A proposal looks sound until people, delays or failures interact. |
| `/dissent` | A consequential decision rests on an account nobody has seriously challenged. |
| `/experiment` | Different explanations call for different actions and a real observation could settle it. |
| `/execute` | You can justify an intervention and need to carry it through to a verified result. |
| `/learn` | Experience changed what you would notice or do next time. |

These are not stages. For instance, `/simulate` can expose a missing guarantee in a nearly finished change. `/vary` might then show that the guarantee belongs to a different boundary. If a local correction suffices, make it. Don't run nine exercises.

## Six protocols

Use `/problem-weave` to obtain independent perspectives and connect overlapping work without losing opposition. `/review` checks an actual artifact against its intent, not its author's confidence. `/ship` handles an authorized delivery or a delivery-path audit. `/salvage` extracts a fresh start when an approach stops paying off. `/distill` curates learning across episodes with human approval. `/teach-oh` helps a project establish its own constraints, decision rights and working practices.

## Carry understanding, not reports

Work in conversation unless the project already has a place for this knowledge or asks you to create one. In a named `.oh/<name>.md` or equivalent, keep the current account near the decision it informs. Have one writer integrate discoveries. Preserve the reason for a changed conclusion rather than leaving contradictory phase reports for the next person to reconcile.

For the purchasing example, the useful handoff might be:

> We expected a lower unit price to reduce total cost. Last week's urgent order needed a courier that cost more than the discount. Compare landed cost by required date. We haven't established how often this happens. Before changing all orders, check the last quarter's invoices against delivery deadlines.

A test can preserve a distinction better than a paragraph. A protected decision needs an owner, not another test. If using Outcomes, keep intent, ownership and commitments on the Strategy & Tactics tree; link shared dependencies, contrary evidence and counterexamples where they can be found from each affected decision. A tree of responsibilities need not be a tree of reality. A proposal is not permission to issue work, publish records or deploy.

## Optional integrations

- The OMP hook `hooks-omp/oh-skills-phase.ts` retains its installation path. It suggests a relevant operation or protocol from the current request, not from completed headings. It doesn't execute anything. In `.oh/skills-config.json`, `projectSkills` limits suggestions, `disabledSkills` excludes them and `useAgents: false` prefers skills over installed agents. Restart OMP after changing settings.
- Agent files for OMP and Claude are generated from these cards, not maintained as separate prompts. Stage a **new** directory with `python3 -B scripts/build_agents.py omp /tmp/oh-omp` or `python3 -B scripts/build_agents.py claude /tmp/oh-claude`. Review before installing. See the [project installation instructions](teach-oh/references/install.md).
- Upgrading from phase-based OH: replace `problem-space` and `problem-statement` with `frame` or `vary` according to the need, and `solution-space` with `compose`, `simulate` or `experiment`. Retire old phase copies after checking for local edits. Replace references in local automation and remove `phaseOverrides`. Existing session files remain evidence, not a progress cursor. External tools that require the old command names need their own update.

## Maintain and compare

Edit the operation or protocol in `<name>/SKILL.md`. Edit shared guidance once in `foundation.md`, then use `python3 -B scripts/validate_skill_contracts.py --sync` to refresh the marked regions of the portable cards. Keep each UI entry in `<name>/agents/openai.yaml` and each optional reference beside its card.

```sh
python3 -B scripts/validate_skill_contracts.py
python3 -B -m unittest discover -s scripts
bun test ./hooks-omp/tests/oh-skills-phase.test.ts
```

These checks cover packaging and routing, not judgment. For a behavioral comparison, give the open-choice bench the checkout or commit as a candidate. Compare against no skills and pinned previous versions using the same cases and runner. Freeze each initial response before exposing changes. Look for a decision that should change, a nearby one that shouldn't, guarantees lost during a repair, and machinery bought for a future that never arrives. The [earlier hidden-check results](https://github.com/open-horizon-labs/skills/pull/21) concern a different experiment, not this version.

## License

MIT
