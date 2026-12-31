#!/usr/bin/env python3
"""Stage standalone OMP or Claude agents in a new directory. Does not install them."""

import argparse
from pathlib import Path
from shutil import copyfile

from validate_skill_contracts import REFERENCE, ROOT, Card, load_cards

# Analysis agents hand discoveries back to the owner, never write shared state.
TOOLS = {
    "omp": ("read, grep, find, web_search", "write, edit", "bash", "task"),
    "claude": ("Read, Grep, Glob, WebFetch, WebSearch", "Write, Edit", "Bash", "Agent"),
}


def agent(card: Card, host: str) -> str:
    read, edit, run, delegate = TOOLS[host]
    tools = [read]
    if card.name in {"execute", "experiment", "ship", "distill", "teach-oh"}:
        tools.append(edit)
    if card.name in {"execute", "experiment", "ship"}:
        tools.append(run)
    if card.name in {"problem-weave", "execute"}:
        tools.append(delegate)
    header = ["---", f"name: oh-{card.name}", f"description: {card.description}", f"tools: {', '.join(tools)}"]
    if host == "omp" and delegate in tools:
        header.append("spawns: task, explore")
    header.extend(["---", "", "Use the caller's scope and evidence. Return findings to the coordinator; "
                   "don't write shared records unless explicitly assigned and authorized.", ""])
    body = REFERENCE.sub(lambda m: f"](references/{card.name}/{Path(m[1]).name})", card.body)
    return "\n".join(header) + "\n" + body


def build(host: str, destination: Path, root: Path = ROOT) -> None:
    cards = load_cards(root)
    destination.mkdir(parents=True, exist_ok=False)
    for card in cards:
        (destination / f"oh-{card.name}.md").write_text(agent(card, host), encoding="utf-8")
        for link in card.references:
            target = destination / "references" / card.name / Path(link).name
            target.parent.mkdir(parents=True, exist_ok=True)
            copyfile(root / card.name / link, target)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", choices=TOOLS)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        build(args.host, args.destination)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"Staged {args.host} agents in {args.destination}. Nothing installed.")


if __name__ == "__main__":
    main()
