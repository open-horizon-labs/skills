#!/usr/bin/env python3
"""Validate skill prompt workflow contracts.

This intentionally checks structural contracts that have caused review findings:
section anchors emitted by output templates must match session handoff anchors,
obligations carried in one phase must be preserved for the next phase, and
agent copies must include the same critical contract fields as the source skill.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

ANCHOR_CONTRACTS = {
    "aim/SKILL.md": "Aim",
    "problem-space/SKILL.md": "Problem Space",
    "problem-weave/SKILL.md": "Problem Weave",
    "problem-statement/SKILL.md": "Problem Statement",
    "solution-space/SKILL.md": "Solution Space",
    "execute/SKILL.md": "Execute",
    "review/SKILL.md": "Review",
    "dissent/SKILL.md": "Dissent",
    "salvage/SKILL.md": "Salvage",
    "ship/SKILL.md": "Ship",
    "agents-claude/oh-aim.md": "Aim",
    "agents-claude/oh-problem-space.md": "Problem Space",
    "agents-claude/oh-problem-weave.md": "Problem Weave",
    "agents-claude/oh-problem-statement.md": "Problem Statement",
    "agents-claude/oh-solution-space.md": "Solution Space",
    "agents-claude/oh-execute.md": "Execute",
    "agents-claude/oh-ship.md": "Ship",
    "agents-omp/oh-aim.md": "Aim",
    "agents-omp/oh-problem-space.md": "Problem Space",
    "agents-omp/oh-problem-weave.md": "Problem Weave",
    "agents-omp/oh-problem-statement.md": "Problem Statement",
    "agents-omp/oh-solution-space.md": "Solution Space",
    "agents-omp/oh-execute.md": "Execute",
    "agents-omp/oh-ship.md": "Ship",
}

LEGACY_TOP_LEVEL_HEADERS = {
    "## Problem Space Map": "use `## Problem Space` as the persisted section anchor",
    "## Review Summary": "use `## Review` as the persisted section anchor",
    "## Execution Complete": "use `## Execute` with `### Execution Complete` underneath",
    "## Solution Space Analysis": "use `## Solution Space` with `### Solution Space Analysis` underneath",
    "## Dissent Report": "use `## Dissent` with `### Dissent Report` underneath",
    "## Salvage Report": "use `## Salvage` with `### Salvage Report` underneath",
    "## Ship Report": "use `## Ship` with `### Ship Report` underneath",
}

SOLUTION_SPACE_FILES = (
    "solution-space/SKILL.md",
    "agents-claude/oh-solution-space.md",
    "agents-omp/oh-solution-space.md",
)

PROBLEM_WEAVE_FILES = (
    "problem-weave/SKILL.md",
    "agents-claude/oh-problem-weave.md",
    "agents-omp/oh-problem-weave.md",
)

PHRASE_CONTRACTS = {
    **{
        rel: (
            "### Wiring Follow-up",
            "$record",
            "/oh-plan <session>",
            "### Sufficiency Groups",
            "Parent step",
            "Disposition",
            "Review trigger",
        )
        for rel in PROBLEM_WEAVE_FILES
    },
    "solution-space/SKILL.md": (
        "### Risk Retirement Plan",
        "Risk retirement checks:",
        "risk-retirement checks",
        "- Stop/pivot triggers:",
        "Planned Disposition",
        "Accepted with rationale",
        "Tempting Patch This Must Fail",
        "adversarial check",
        "### S&T Selection",
        "Selected-step sufficiency:",
        "S&T step IDs",
    ),
    "agents-claude/oh-solution-space.md": (
        "### Risk Retirement Plan",
        "Risk retirement checks:",
        "risk-retirement checks",
        "- Stop/pivot triggers:",
        "Planned Disposition",
        "Accepted with rationale",
        "Tempting Patch This Must Fail",
        "adversarial check",
        "### S&T Selection",
        "Selected-step sufficiency:",
        "S&T step IDs",
    ),
    "agents-omp/oh-solution-space.md": (
        "### Risk Retirement Plan",
        "Risk retirement checks:",
        "risk-retirement checks",
        "- Stop/pivot triggers:",
        "Planned Disposition",
        "Accepted with rationale",
        "Tempting Patch This Must Fail",
        "adversarial check",
        "### S&T Selection",
        "Selected-step sufficiency:",
        "S&T step IDs",
    ),
    "execute/SKILL.md": (
        "### Risk Retirement",
        "risk-retirement checks",
        "risk-retirement results",
        "Every model-checkable named risk gets a check before completion",
        "do not downgrade a handed-off check",
        "Tempting Patch This Check Fails",
        "Do not count a non-adversarial check as retirement",
    ),
    "agents-claude/oh-execute.md": (
        "### Risk Retirement",
        "risk-retirement checks",
        "risk-retirement results",
        "Every model-checkable named risk gets a check before completion",
        "do not downgrade a handed-off check",
        "Tempting Patch This Check Fails",
        "Do not count a non-adversarial check as retirement",
    ),
    "agents-omp/oh-execute.md": (
        "### Risk Retirement",
        "risk-retirement checks",
        "risk-retirement results",
        "Every model-checkable named risk gets a check before completion",
        "do not downgrade a handed-off check",
        "Tempting Patch This Check Fails",
        "Do not count a non-adversarial check as retirement",
    ),
    "review/SKILL.md": (
        "### Risk Retirement Review",
        "Risk retirement complete?",
        "risk-retirement review",
        "incomplete execution",
        "better explains the problem",
        "non-adversarial check",
        "missing/adversarial check",
    ),
}

REFERENCE_MIRRORS = {
    "problem-statement/references/framing.md": (
        "agents-claude/references/framing.md",
        "agents-omp/references/framing.md",
    ),
    "solution-space/references/depth.md": (
        "agents-claude/references/depth.md",
        "agents-omp/references/depth.md",
    ),
    "execute/references/drift-boundaries.md": (
        "agents-claude/references/drift-boundaries.md",
        "agents-omp/references/drift-boundaries.md",
    ),
    "ship/references/reality-contact.md": (
        "agents-claude/references/reality-contact.md",
        "agents-omp/references/reality-contact.md",
    ),
    "dissent/references/flow-and-constraints.md": (
        "problem-space/references/flow-and-constraints.md",
        "agents-claude/references/flow-and-constraints.md",
        "agents-omp/references/flow-and-constraints.md",
    ),
    "dissent/references/evidence-quality.md": (
        "problem-space/references/evidence-quality.md",
        "execute/references/evidence-quality.md",
        "agents-claude/references/evidence-quality.md",
        "agents-omp/references/evidence-quality.md",
    ),
    "dissent/references/experimental-rigor.md": (
        "execute/references/experimental-rigor.md",
        "review/references/experimental-rigor.md",
        "agents-claude/references/experimental-rigor.md",
        "agents-omp/references/experimental-rigor.md",
    ),
}

REF_LINK_RE = re.compile(r"\((references/[^)\s]+\.md)\)")


def tracked_files() -> set[str]:
    output = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True)
    return set(output.splitlines())


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def top_level_header_exists(text: str, header: str) -> bool:
    return re.search(rf"^{re.escape('## ' + header)}\s*$", text, re.MULTILINE) is not None


def fail(failures: list[str], rel: str, message: str) -> None:
    failures.append(f"{rel}: {message}")


def quoted_interface_value(text: str, key: str) -> str | None:
    match = re.search(rf'^  {re.escape(key)}: "([^"]+)"\s*$', text, re.MULTILINE)
    return match.group(1) if match else None


def validate() -> list[str]:
    tracked = tracked_files()
    failures: list[str] = []

    for rel, anchor in ANCHOR_CONTRACTS.items():
        if rel not in tracked:
            fail(failures, rel, "expected tracked skill file is missing")
            continue
        text = read(rel)
        handoff = f"replace or append `## {anchor}`"
        if handoff not in text:
            fail(failures, rel, f"session handoff must name literal anchor `{handoff}`")
        if not top_level_header_exists(text, anchor):
            fail(failures, rel, f"output template must emit top-level `## {anchor}`")

    for rel in sorted(p for p in tracked if p.endswith(".md")):
        text = read(rel)
        for legacy, replacement in LEGACY_TOP_LEVEL_HEADERS.items():
            if re.search(rf"^{re.escape(legacy)}\s*$", text, re.MULTILINE):
                fail(failures, rel, f"legacy top-level header `{legacy}` remains; {replacement}")

    for rel in SOLUTION_SPACE_FILES:
        text = read(rel)
        try:
            handoff_text = text.split("## Session Handoff", 1)[1]
        except IndexError:
            fail(failures, rel, "missing `## Session Handoff` section")
            continue
        if "risk-retirement checks" not in handoff_text:
            fail(failures, rel, "solution-space handoff must preserve `risk-retirement checks` for execute")

    for rel, phrases in PHRASE_CONTRACTS.items():
        text = read(rel)
        for phrase in phrases:
            if phrase not in text:
                fail(failures, rel, f"missing contract phrase `{phrase}`")

    for skill_file in sorted(ROOT.glob("*/SKILL.md")):
        skill_name = skill_file.parent.name
        rel = f"{skill_name}/agents/openai.yaml"
        metadata_file = ROOT / rel
        if not metadata_file.is_file():
            fail(failures, rel, "every first-class skill requires UI metadata")
            continue

        metadata = metadata_file.read_text(encoding="utf-8")
        display_name = quoted_interface_value(metadata, "display_name")
        short_description = quoted_interface_value(metadata, "short_description")
        default_prompt = quoted_interface_value(metadata, "default_prompt")

        if not display_name:
            fail(failures, rel, "missing quoted `interface.display_name`")
        if not short_description:
            fail(failures, rel, "missing quoted `interface.short_description`")
        elif not 25 <= len(short_description) <= 64:
            fail(failures, rel, "`short_description` must be 25-64 characters")
        if not default_prompt:
            fail(failures, rel, "missing quoted `interface.default_prompt`")
        elif f"${skill_name}" not in default_prompt:
            fail(failures, rel, f"`default_prompt` must mention `${skill_name}`")

    prompt_files = [
        *sorted(ROOT.glob("*/SKILL.md")),
        *sorted(ROOT.glob("agents-claude/oh-*.md")),
        *sorted(ROOT.glob("agents-omp/oh-*.md")),
    ]
    for prompt_file in prompt_files:
        rel = prompt_file.relative_to(ROOT).as_posix()
        refs = sorted(set(REF_LINK_RE.findall(prompt_file.read_text(encoding="utf-8"))))
        for ref in refs:
            if not (prompt_file.parent / ref).is_file():
                fail(failures, rel, f"missing referenced file `{ref}`")
        if prompt_file.parent.name in {"agents-claude", "agents-omp"}:
            skill_name = prompt_file.stem.removeprefix("oh-")
            source_file = ROOT / skill_name / "SKILL.md"
            if source_file.is_file():
                source_refs = sorted(
                    set(REF_LINK_RE.findall(source_file.read_text(encoding="utf-8")))
                )
                if refs != source_refs:
                    fail(
                        failures,
                        rel,
                        f"reference links {refs} drift from `{skill_name}/SKILL.md` {source_refs}",
                    )

    for canonical, mirrors in REFERENCE_MIRRORS.items():
        canonical_path = ROOT / canonical
        if not canonical_path.is_file():
            fail(failures, canonical, "canonical reference file is missing")
            continue
        expected = canonical_path.read_text(encoding="utf-8")
        for mirror in mirrors:
            mirror_path = ROOT / mirror
            if not mirror_path.is_file():
                fail(failures, mirror, f"missing mirror of `{canonical}`")
                continue
            if mirror_path.read_text(encoding="utf-8") != expected:
                fail(failures, mirror, f"mirror drifted from canonical `{canonical}`")

    install_rel = "teach-oh/references/install.md"
    install_text = read(install_rel)
    omp_refs = sorted(p.name for p in (ROOT / "agents-omp/references").glob("*.md"))
    claude_refs = sorted(p.name for p in (ROOT / "agents-claude/references").glob("*.md"))
    if omp_refs != claude_refs:
        fail(
            failures,
            "agents-omp/references",
            f"agent reference sets differ: omp={omp_refs}, claude={claude_refs}",
        )
    for name in sorted(set(omp_refs) | set(claude_refs)):
        if f"`references/{name}`" not in install_text:
            fail(failures, install_rel, f"install guide does not list `references/{name}`")

    return failures


def main() -> int:
    failures = validate()
    if failures:
        print("Skill contract validation failed:", file=sys.stderr)
        for item in failures:
            print(f"- {item}", file=sys.stderr)
        return 1
    print("Skill contract validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
