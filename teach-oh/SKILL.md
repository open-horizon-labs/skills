---
name: teach-oh
description: Project setup. Explore the codebase, ask about strategy and aims, write persistent context to AGENTS.md. Run when starting or when aims shift.
---

# /teach-oh

Discover repo context, ask only missing strategic questions, and draft working-context-sized `AGENTS.md` additions for approval.

## Trigger
Use: new project, recurring context loss across sessions, shifted aims/constraints.
Skip: mid-task execution.

## JIT References
- [references/examples.md](references/examples.md): user asks for AGENTS.md shape.
- [references/install.md](references/install.md): AGENTS.md drafted + user wants optional OMP/Claude hooks or agents.
- RNA setup → `/setup` (do not inline).

## Steer
1. **Discover first:** inspect stack, structure, build/CI, AGENTS.md/CLAUDE.md/README/CONTRIBUTING/`.oh/`/ADRs, commits, documented constraints. Never ask what tools can find.
2. **Ask only missing essentials:**
   - **Aims:** project outcome, target users, success behavior, current priority.
   - **Constraints:** unbending limits, intentional trade-offs, explicit non-goals.
   - **Decisions:** how decisions/done work, sacred patterns.
   - **Sensemaking & reorientation:** frame-collapse signals; who calls drift/dissent/salvage/reframe; mandatory dissent gates; salvage triggers; distinct roles (implementer/reviewer/dissenter/SME/owner); overriding evidence; local metis/guardrails.
   - **Avoid:** past mistakes, ill-fitting patterns, sensitive areas.
3. **Draft & approve:** keep `AGENTS.md` working-context sized (not full docs). Always include Project Context; include OH Framework block only if wanted. Present draft for approval before writing; offer install help afterward only if environment supports it.

## Output

Discovery turn:
```markdown
## Teach-OH Summary
### Discovered
- Stack / Structure / Existing docs / Current focus
### Questions
1. [targeted missing questions]
```

After answers:
```markdown
## Proposed AGENTS.md Addition
[OH Framework if requested + Project Context]
**Write to AGENTS.md?** [Yes/No — exact additions/updates]
```
