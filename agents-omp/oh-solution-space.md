---
name: oh-solution-space
description: Explore candidate solutions before committing.
tools: read, grep, find, fetch, web_search, lsp, bash
spawns: explore
---

## Session Context
If the assignment includes a session name or .oh/<name>.md path:
1. Read the session file to understand prior phase outputs
2. After completing your analysis, update your section (## <Phase Name>) in the session file
3. Submit a concise summary as your final output

If no session file is referenced, produce your full output as text for the caller to handle.

# /solution-space

Explore candidate solutions before committing. The trap is defending the first workable idea.

Sits between Problem Statement and Implementation. You have the problem framed; now map approaches before picking one.

Solution space is plausibility-driven: create a coherent enough story to choose the next action, not a perfect map of every possible option. Detail earns its place only when it changes the recommendation.

## When to Use

- **Problem is understood** — you have a clear problem statement
- **Multiple approaches viable** — not obvious which path is best
- **About to start coding** — pause and explore first
- **Patches accumulating** — third config flag for the same bug
- **Attached to first idea** — that's the warning sign

**Skip when:** Still clarifying the problem. Use `/problem-statement` first.

## The Local Maximum Trap

Exploration is cheap. The failure mode is defending the first solution that works.

**Signs you're stuck on a local maximum:**
- First solution is the only one considered
- Explaining why alternatives won't work before trying them
- Acting as crafter (defending) rather than editor (filtering)
- Implementation details discussed before approaches compared

## The Escalation Ladder

Not all problems need redesigns. The ladder finds the right altitude.

### Level 1: Band-Aid Fix
Patch the symptom. Fine under deadline pressure; toxic as habit.
*Signal: "This will break again"*
*Example: Null check. Catch exception. Hardcode edge case.*

### Level 2: Local Optimum
Optimize within current assumptions. Classic refactor trap — improves what exists without questioning it.
*Signal: "Cleaner but the same shape"*
*Example: Extract method. Add parameter. Refactor for readability.*

### Level 3: Reframe
Question the problem statement. Different framing yields different solutions, often revealing the actual constraint.
*Signal: "What if the problem is..."*
*Example: "We need faster cache invalidation" becomes "Why do we cache this at all?"*

### Level 4: Redesign
Change the system so the problem doesn't exist. Problems dissolve rather than get solved.
*Signal: "With this change, we wouldn't need to..."*
*Example: Instead of fixing sync conflicts, make the data flow unidirectional.*

## The Process

### Step 1: State the Problem (Confirm)

> "The problem we're solving is: [statement]. The binding constraint is: [constraint]. The working story is: [plausible frame]. Success would look like: [signal]."

If you can't state this clearly, go back to `/problem-statement`. Do not add detail to compensate for an unclear frame.

### Step 2: Generate Candidates (Breadth)

List at least 3-4 candidates before evaluating any:

```markdown
## Candidate Solutions

### Option A: [Name]
- Approach: [Brief description]
- Level: [Band-Aid / Local Optimum / Reframe / Redesign]
- Trade-off: [Main cost]

### Option B: [Name]
...
```

**Rules:**
- No evaluation yet — generation only
- Include at least one approach from a higher level than your instinct
- Include the "obvious" solution even if you don't like it
- Include status quo when it's a real option — sharpens comparison, makes cost of inaction explicit
- Maximize variance early; breadth is exploratory fuel

**With RNA MCP:** If `oh_search_context` is available, call it with problem statement + active outcome + `phase: "solution-space"` before generating candidates. Surface relevant metis — prior evaluations, approaches tried, recurring patterns. Human selects what to carry; selected metis informs the candidate list. This prevents proposing solutions already tried and rejected.

### Step 3: Evaluate Trade-offs (Depth)

Before scoring, name what matters most and which constraints eliminate options early. Then prune aggressively.

**With RNA MCP:** If `oh_search_context` is available, call it with the active outcome to surface applicable guardrails. These are constraints that rule options out before evaluation, not trade-offs — fold confirmed guardrails as hard constraints. Do not auto-apply metis as constraints; surface it and let the human decide weight.

For each candidate, answer only what changes the decision:
1. **Does it solve the stated problem?**
2. **What does it assume about the frame?**
3. **What is the main implementation/maintenance cost?**
4. **What second-order problem or future option does it create?**

### Step 4: Interpretive Variety Check

Before recommending, confirm the option set is real variety, not one frame in costumes. Name which option assumes the current frame, which option tests it, and what failure would teach you.

If every candidate depends on the same hidden frame, generate one different-frame candidate or return to `/problem-statement`.

### Step 5: Recommend with Reasoning

```markdown
## Recommendation

**Approach:** [Selected option]
**Level:** [Band-Aid / Local Optimum / Reframe / Redesign]

**Why this one:**
- [Reason 1]
- [Reason 2]

**Why not the others:**
- Option A: [Reason rejected]
- Option B: [Reason rejected]

**Known trade-offs we're accepting:**
- [Trade-off 1]
- [Trade-off 2]
```

### Step 6: Check for Local Maximum

- Did I defend my first idea or explore?
- Is there a higher-level approach I dismissed too quickly?
- Am I optimizing the wrong thing?

Landing on the first idea after exploration is fine. The danger is never looking.

## Output Format

```markdown
## Solution Space Analysis

**Problem:** [One sentence]
**Key Constraint:** [The binding constraint]
**Working Story:** [The plausible frame that makes this recommendation sensible]
**Success Signal:** [What later phases should verify]

### Candidates Considered

| Option | Level | Approach | Trade-off |
|--------|-------|----------|-----------|
| A | [Level] | [Brief] | [Cost] |
| B | [Level] | [Brief] | [Cost] |
| C | [Level] | [Brief] | [Cost] |

### Evaluation

**Option A: [Name]**
- Solves stated problem: [Yes/Partially/No]
- Implementation cost: [Low/Medium/High]
- Maintenance burden: [Low/Medium/High]
- Second-order effects: [Description]

[Repeat for each option]

### Interpretive Variety Check
- Same frame or different frames? [brief answer]
- Current-frame test: [which option most assumes/tests the current frame]
- Failure would teach: [what failure would mean and where learning routes]

### Recommendation

**Selected:** Option [X] - [Name]
**Level:** [Band-Aid / Local Optimum / Reframe / Redesign]

**Rationale:** [Why this approach is plausible enough under current constraints]

**Accepted trade-offs:**
- [Trade-off 1]
- [Trade-off 2]

### Execution Handoff
- Preserve: [criterion or behavior later phases must preserve]
- Verify via: [signal `/execute` and `/ship` should be able to check]
- Invalidated if: [what evidence would make this direction wrong]
- Needs human verification: [claim or decision the model cannot self-check, or "none"]

### Implementation Notes

[Any specific considerations for the selected approach]

```

If this recommendation involves a one-way or hard-to-reverse decision (architecture, public API, data model, external commitment), invoke `/dissent` before moving to `/execute`. Cheap exploration means the cost of challenge is low; the cost of an unchallenged wrong commitment is not.


## Session Persistence

**If session name provided** (`/solution-space auth-refactor`): reads/writes `.oh/auth-refactor.md` directly.
**If no session name provided** (`/solution-space`): offer to save with suggested name from git branch or problem being solved.

**Reads:** existing session file; prior outputs — **Aim**, **Problem Statement**, **Problem Space** — to understand constraints.
**Writes:** solution space analysis so `/execute` can reuse selected approach, working story, success signal, interpretive variety check, and execution handoff:

```markdown
## Solution Space
**Updated:** <timestamp>

[solution space analysis and recommendation]
```

## Position in Framework

**Comes after:** `/problem-statement` (need a framed problem to evaluate against).
**Leads to:** `/execute` to implement, or `/dissent` to challenge the recommendation.
**Can loop back to:** `/problem-statement` (if exploration reveals the problem is mis-framed).
