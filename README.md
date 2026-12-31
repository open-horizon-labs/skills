# Open Horizons Skills

Open Horizons is a set of questions people and agents can use to find options neither started with. Try changing something in a situation and working out what follows. Sometimes the most useful discovery is **what to change in the picture itself**.

> **Educator:** Classes can now enter the gallery at either end. Do we need a second script for the portrait mystery?
>
> **Agent:** Keep every stop and walk the tour backwards. Where would the children know too much, or too little?
>
> **Educator:** Just the letter. It names the sitter. We want the children to argue from both portraits before they read it.
>
> **Agent:** What if the teacher carries the letter in an envelope and opens it after the class makes its case? Can the portraits come in either order now?

The order of *rooms* looked important. The order of *discoveries* might be enough. That suggests a new possibility: two groups could walk in opposite directions and meet to compare theories before opening one envelope. There's also a quick way to break the idea: can someone read the answer on a wall label?

A question like that is a tool for doing the work, not homework for the user. If someone just needs a typo fixed, fix it.

## Try a skill

From a checkout of this revision, load the folder you want with an Agent Skills client. For example, `npx skills add . -a claude-code --skill vary` installs a project skill. To try one in OMP without changing your global installation, start `omp --no-skills --skill "$PWD/vary"` from this checkout. Use a clean project or a new session when comparing versions. The checked-in cards already contain the shared practice; they don't require a running service or this repository at runtime.

Give a skill the actual work and the point of uncertainty. For example: “`/simulate` Two classes take this tour ten minutes apart. Use the attached guide. Where could the first class spoil the mystery for the second?” You don't need a project setup, an earlier skill or a special output format.

## Thirteen operations

| Try | When you want to know… |
|---|---|
| `/aim` | Could we deliver exactly what's requested and still leave someone no better off? |
| `/frame` | What else might explain this if we followed a different part of the story? |
| `/mechanism` | How did these facts come to be true? What could change one without touching the other? |
| `/knowledge` | Who could know enough to decide, and when would it still make a difference? |
| `/discrimination` | What different stories go by the same name here? Would we act differently? |
| `/practice` | What did someone notice in a hard call that the usual explanation leaves out? |
| `/vary` | Which differences change the answer? Which things must stay related even if we rearrange them? |
| `/compose` | What's the least we need to provide, and what else would that let us do? |
| `/simulate` | What happens next, once people notice, respond and try again? |
| `/dissent` | Where would we find evidence the favored account misses? |
| `/experiment` | What small, safe comparison could change the choice? |
| `/execute` | How do we make the authorized change and check the result where people rely on it? |
| `/learn` | Knowing what happened, what could we recognize in time to choose differently next time? |

Use one, or let a discovery in one change the work in another. Reversing the walk with `/vary` exposed a relationship. `/compose` moved responsibility for the reveal from the route to the teacher. `/simulate` could send us back to `/aim`: does it matter that children guess correctly, or that they can make a case from what they saw? There's no prescribed order.

If it's hard to see *what* to vary, pick the way into the problem that looks most promising. For instance, `/practice` could recover the moment a teacher decided to open the letter early. `/knowledge` could instead ask what the teacher can see in the room that a guide written last year couldn't anticipate. Try what you learn against another class. Neither move requires the other.

## Six protocols

| Try | When the work calls for… |
|---|---|
| `/problem-weave` | Independent accounts, with conflicts and dependencies preserved when choosing what to do together. |
| `/review` | A second opinion on an implementation, draft, lesson or experiment, grounded in the actual work. |
| `/ship` | A read-only delivery audit, or an explicitly authorized release verified at its destination. |
| `/salvage` | A fresh starting point that keeps useful evidence and leaves everyone's work intact. |
| `/distill` | A human decision about which lessons across sessions still belong in project guidance. |
| `/teach-oh` | Helping a newcomer recognize a consequential local choice and find a useful practice without prescribing a workflow. |

## What to carry forward

Keep the discovery where it changes a decision. The gallery might need just a direction in the teacher's copy: “Before opening the letter, ask for evidence from **both** portraits.” A walkthrough predicts what that instruction will do. Watching a class use it could tell us something different.

Work in conversation unless there's an agreed place for the knowledge. In a named `.oh/<name>.md` or equivalent, have one designated writer update the relevant claim or choice, linking the evidence, disagreements and conditions for revisiting it. Don't accumulate a report per skill.

If using Outcomes, keep intent, ownership and commitments on the Strategy & Tactics tree. Link shared dependencies, counterexamples and contrary evidence wherever they affect a decision. The tree shows who is responsible for what; it needn't force every explanation into a single branch. A proposal is not permission to issue work, publish records or deploy.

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
