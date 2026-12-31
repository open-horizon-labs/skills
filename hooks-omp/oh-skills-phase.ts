/** Optional OMP hook. Copy this file alone to .omp/hooks/ or ~/.omp/agent/hooks/. */
import { readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import type { HookAPI } from "@oh-my-pi/pi-coding-agent";

// Match a need, not a topic or a generic verb like “build”, “check” or “compare”.
const signals: [slug: string, pattern: RegExp, question: string][] = [
	["aim", /\b(who (should benefit|benefits)|what are we trying to achieve|what outcome (do we want|matters)|what should change for (our |the )?users|define (the |our )?desired outcome)\b/i,
		"Who should be better off, and what must stay intact?"],
	["problem-statement", /\b((explore|find|propose|generate|what are) (the |some )?(competing|alternative) explanations|what else (could|would) explain|solving the wrong problem|reframe (this|the) problem|(write|draft|clarify) (our |the |a )?problem statement)\b/i,
		"Which explanation would change the decision?"],
	["problem-space", /\b(how did (these (facts|things)|this) (come to be true|become true)|trace (the )?(independent|shared) causes of|what could change one without (changing|touching) the other)\b/i,
		"What could have made one of these facts different?"],
	["problem-space", /\b(who (knew|knows) what (and )?when|who (would|could) (have )?(know|known) (enough|in time) to|where (was|is) the knowledge to decide)\b/i,
		"Who could know enough while there's still time to act?"],
	["problem-space", /\b(what (different (stories|cases)|distinctions) (does|do|could|might) (this|that|our|these) (term|word|label|category|status|labels) (hide|collapse|lump together)|what goes by the same name)\b/i,
		"Which cases behind that description would we handle differently?"],
	["problem-space", /\b(reconstruct (a|the|their|that) (hard|difficult|tough) (decision|call)|what did (the |our )?(practitioner|expert|operator) (notice|pick up on)|elicit (local |their )?(tacit knowledge|know.how))\b/i,
		"What did someone notice in the moment that changed the call?"],
	["problem-space", /\b(what can (we )?vary independently|what (has to|must) (move|vary|change) together|independent (axes|dimensions) of (change|variation)|degrees of freedom do we have)\b/i,
		"What can vary independently, and what moves together?"],
	["problem-space", /\b((what|which) (new )?constraints (does|did|would|could|will) (our (own )?|this |the )(proposal|design|solution|approach) (introduce|create|impose|add)|(identify|discover|find|test) (the )?constraints (introduced|created|imposed|added) by (our (own )?|this |the )(proposal|design|solution|approach))\b/i,
		"Which constraints would disappear if we dropped our proposal?"],
	["solution-space", /\b((explore|generate|propose) (some |the )?(alternative|competing) (solutions|approaches|designs))\b/i,
		"Which trade-offs would make one approach preferable to another?"],
	["solution-space", /\b((smallest|minimal|minimum) set of (reusable )?(capabilities|primitives|building blocks)|combine (these |the )?(primitives|capabilities) to (cover|support|generate))\b/i,
		"What could we remove and still produce the needed cases?"],
	["simulate", /\b(play out (this|the|a) scenario|walk through (the )?(downstream|second.order) (effects|consequences)|simulate (how|what happens|the rollout)|how (would|will) this play out)\b/i,
		"What happens when other people adapt or usage grows?"],
	["dissent", /\b(devil['’]s advocate|strongest (case|argument) against|seek (out )?(contrary|disconfirming) evidence|challenge (our|this|the) (assumption|decision|consensus|plan))\b/i,
		"What independent evidence cuts against the favored choice?"],
	["problem-statement", /\b((what|which) (observation|experiment|measurement|test) (could|would|will) (distinguish|discriminate|separate|tell)|design (an? |the )?(field test|experiment)|test this (hypothesis|assumption) in (practice|production|the field))\b/i,
		"Which real observation would make us choose differently?"],
	["execute", /\b(implement|build|apply|carry out) (the |our |this )?(chosen|agreed|approved|selected) (approach|change|design|plan|intervention|fix|solution)\b/i,
		"How can we make the chosen change and verify its effect?"],
	["problem-statement", /\b(what did we learn from|update (our|the) (model|assumptions) (from|based on|in light of)|how (does|should) (this|the) evidence change)\b/i,
		"What belief changes, and where does the evidence apply?"],
	["problem-weave", /\b(weave (together )?(the |these |our )?(frames|problem statements|perspectives)|overlap and opposition|map (the )?(overlaps|conflicts|dependencies) (across|between) (the |these )?(layers|frames|teams|perspectives))\b/i,
		"Where do independent accounts overlap or pull against each other?"],
	["review", /\b(review (this|the|my|our) (diff|patch|changes|pull request|pr|implementation)|check (this|the) (diff|patch|implementation) against|review before (we )?(merge|commit|merging|committing))\b/i,
		"Where could the actual change miss its intent?"],
	["ship", /\b(ship (this|the) (change|fix|release|version)|deploy (this |the release )?to (prod|production)|roll (this|the release) out to users|get this (change |fix )?to users)\b/i,
		"What approvals and checks stand between this change and a working install?"],
	["salvage", /\b(going in circles|keep reversing (course|direction)|salvage (the |our )?(learning|work)|what (can|should) we (keep|save) before (restarting|starting over))\b/i,
		"What is worth keeping if we abandon this approach?"],
	["distill", /\b(distill (the |our )?(lessons|patterns|learnings) (across|from)|recurring (lessons|patterns) across sessions|curate (our |the )?(metis|guardrails))\b/i,
		"Which recurring lessons merit retaining, revising or dropping?"],
	["teach-oh", /\b(set up|configure|initialize|introduce) (open horizons|oh skills)\b/i,
		"Which project conventions should guide future sessions?"],
];

function requestSignal(prompt: string) {
	if (/(?:^|\W)[/$][\w-]|```|\b(don['’]t|do not|never|avoid)\b/i.test(prompt)) return;
	let match;
	for (const signal of signals) {
		if (!signal[1].test(prompt)) continue;
		if (match && match[0] !== signal[0]) return; // Don't choose between skills.
		match ??= signal;
	}
	return match;
}

interface Config {
	projectSkills?: string[];
	disabledSkills?: string[];
	useAgents?: boolean;
}

function readConfig(cwd: string): Config | undefined {
	try {
		const config = JSON.parse(readFileSync(join(cwd, ".oh", "skills-config.json"), "utf8"));
		if (!config || typeof config !== "object" || Array.isArray(config)) return;
		if (config.projectSkills !== undefined && !Array.isArray(config.projectSkills)) return;
		if (config.disabledSkills !== undefined && !Array.isArray(config.disabledSkills)) return;
		if (config.useAgents !== undefined && typeof config.useAgents !== "boolean") return;
		return config;
	} catch (error) {
		// Missing config means defaults. Unreadable preferences should not generate noise.
		if ((error as NodeJS.ErrnoException).code === "ENOENT") return {};
	}
}

function suggest(prompt: string, cwd: string) {
	const signal = requestSignal(prompt);
	if (!signal) return;
	const [slug, , question] = signal;
	const config = readConfig(cwd);
	if (!config || config.disabledSkills?.includes(slug)) return;
	if (config.projectSkills && !config.projectSkills.includes(slug)) return;

	const agent = `oh-${slug}`;
	let ref = `/${slug}`;
	if (config.useAgents !== false) {
		try {
			const file = statSync(join(cwd, ".omp", "agents", `${agent}.md`), { throwIfNoEntry: false });
			if (file?.isFile()) ref = `${agent} agent`;
		} catch {
			// An inaccessible agent is not an available alternative.
		}
	}
	return `Optional for this request: ${ref}. ${question} No permission to act or delegate is implied.`;
}

export default function (pi: HookAPI) {
	let previous: string | undefined;
	pi.on("session_start", async () => {
		previous = undefined;
	});
	pi.on("before_agent_start", async (event, ctx) => {
		const content = suggest(event.prompt, ctx.cwd);
		if (content === previous) return;
		previous = content;
		if (!content) return;
		return { message: { customType: "oh-suggestion", content, display: true } };
	});
}
