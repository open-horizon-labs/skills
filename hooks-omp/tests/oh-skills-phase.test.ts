import { afterEach, beforeEach, expect, test } from "bun:test";
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import install from "../oh-skills-phase";

// Exercise the message returned to OMP, without requiring an installed OMP runtime.
type Result = { message: { customType: string; content: string; display: boolean } } | undefined;
type Handler = (event: { prompt: string }, ctx: { cwd: string }) => Promise<Result>;
let cwd: string;
const handlers: Record<string, Handler> = {};
const start = () => handlers.session_start({ prompt: "" }, { cwd });
const request = (prompt: string) => handlers.before_agent_start({ prompt }, { cwd });
const configure = (config: object) => writeFileSync(join(cwd, ".oh/skills-config.json"), JSON.stringify(config));

beforeEach(async () => {
	cwd = mkdtempSync(join(tmpdir(), "oh-hook-"));
	mkdirSync(join(cwd, ".oh"));
	install({ on(name: string, handler: Handler) { handlers[name] = handler; } } as unknown as Parameters<typeof install>[0]);
	await start();
});

afterEach(() => rmSync(cwd, { recursive: true, force: true }));

test.each([
	["Who should benefit from this change?", "aim"],
	["What else could explain the delays?", "problem-statement"],
	["Draft a problem statement for the delays.", "problem-statement"],
	["How did these facts come to be true?", "problem-space"],
	["Who could have known enough to decide before closing?", "problem-space"],
	["What different stories might this label hide?", "problem-space"],
	["Help me reconstruct a hard call made last week.", "problem-space"],
	["Reconstruct that hard call. Who knew what when?", "problem-space"],
	["Which constraints are linked, and what can we vary independently?", "problem-space"],
	["What constraints does our own proposal introduce?", "problem-space"],
	["Identify constraints imposed by this design.", "problem-space"],
	["What is the smallest set of primitives that covers these cases?", "solution-space"],
	["Explore alternative approaches to handling delays.", "solution-space"],
	["How would this play out if every team adopted it?", "simulate"],
	["Give me the strongest case against our plan.", "dissent"],
	["What observation would distinguish these competing explanations?", "problem-statement"],
	["What else could explain this? Design a field test.", "problem-statement"],
	["Implement the agreed design.", "execute"],
	["What did we learn from the pilot?", "problem-statement"],
	["Map the conflicts between these perspectives.", "problem-weave"],
	["Please review this patch before merge.", "review"],
	["Roll this out to users.", "ship"],
	["We're going in circles. What can we save?", "salvage"],
	["Distill the lessons across our last few sessions.", "distill"],
	["Set up Open Horizons for this repo.", "teach-oh"],
])("%s → optional /%s", async (prompt, slug) => {
	const result = await request(prompt);
	expect(result?.message.content).toContain(`/${slug}.`);
	expect(result?.message.content).toMatch(/optional/i);
});

test("neither old records nor an ambiguous request choose a skill", async () => {
	writeFileSync(join(cwd, ".oh/unrelated.md"), "## Aim\n## Execute\n");
	for (const prompt of ["continue", "Implement the button", "Compare our options", "Fix the build", "Review this patch and ship this change"]) {
		expect(await request(prompt)).toBeUndefined();
	}
	expect((await request("Who should benefit?"))?.message.content).toContain("/aim");
});

test("a topic alone, distinct needs or explicit commands don't pick a discovery skill", async () => {
	for (const prompt of [
		"Fix the locking mechanism.",
		"Search the knowledge base for practice materials.",
		"Review the discrimination policy.",
		"Document the constraints in our proposal.",
		"What constraints does our proposal introduce? Explore alternative designs.",
		"Reconstruct that hard call. Who knew what when? Design a field test.",
		"Use /problem-space to reconstruct the difficult decision.",
	]) {
		expect(await request(prompt)).toBeUndefined();
	}
});

test("explicit commands, negated requests and code samples do not get hints", async () => {
	for (const prefix of ["  /review", "Please use $problem-weave to", "Run `/some-tool` to", "Don't", "```\n"]) {
		expect(await request(`${prefix} review this diff`)).toBeUndefined();
	}
});

test("disabled wins over allowed; no substitutes, extra suggestions or implicit defaults", async () => {
	configure({ projectSkills: ["ship", "review"], disabledSkills: ["ship"], phaseOverrides: { review: ["dissent"] } });
	expect(await request("Ship this change")).toBeUndefined();
	expect(await request("What else could explain this?")).toBeUndefined();
	const hint = await request("Review this diff");
	expect(hint?.message.content).toContain("/review");
	expect(hint?.message.content).not.toContain("dissent");
	configure({ projectSkills: [] });
	expect(await request("Deploy to production")).toBeUndefined();
});

test("only the matching installed file enables an optional agent, never permission", async () => {
	mkdirSync(join(cwd, ".omp/agents/oh-review.md"), { recursive: true });
	writeFileSync(join(cwd, ".omp/agents/oh-ship.md"), "installed");
	const hint = await request("Deploy to production");
	expect(hint?.message.content).toContain("oh-ship agent");
	expect(hint?.message.content).toMatch(/no permission/i);
	configure({ useAgents: true });
	expect((await request("Review this diff"))?.message.content).toContain("/review");
	expect((await request("Implement the chosen fix"))?.message.content).toContain("/execute");
	configure({ useAgents: false });
	expect((await request("Deploy to production"))?.message.content).toContain("/ship");
});

test("repeat hints stay quiet until the need changes or the session restarts", async () => {
	const prompt = "Review this diff";
	expect(await request(prompt)).toBeDefined();
	expect(await request("Review my patch")).toBeUndefined();
	expect(await request("Continue")).toBeUndefined();
	expect(await request(prompt)).toBeDefined();
	await start();
	expect(await request(prompt)).toBeDefined();
});
