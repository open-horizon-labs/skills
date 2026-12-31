#!/usr/bin/env python3
"""Check the deliverable cards, not an agent's vocabulary or reasoning style."""

import argparse
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OPERATIONS = (
    "aim", "frame", "mechanism", "knowledge", "discrimination", "practice",
    "vary", "compose", "simulate", "dissent", "experiment", "execute", "learn",
)
PROTOCOLS = ("problem-weave", "review", "ship", "salvage", "distill", "teach-oh")
START = "<!-- Generated from foundation.md; edit the source, not this block. -->"
END = "<!-- End shared practice. -->"
REFERENCE = re.compile(r"\]\((references/[^)]+)\)")


@dataclass(frozen=True)
class Card:
    name: str
    description: str
    body: str
    references: tuple[str, ...]


def sync_foundation(root: Path, cards: dict[Path, str], block: str) -> None:
    # Only the delimited region is generated. Refuse to overwrite an ambiguous edit.
    updates = {}
    for path, text in cards.items():
        if START not in text and END not in text:
            updates[path] = f"{text.rstrip()}\n\n{block}\n"
        elif text.count(START) == text.count(END) == 1 and text.index(START) < text.index(END):
            updates[path] = text[:text.index(START)] + block + text[text.index(END) + len(END):]
        else:
            raise ValueError(f"{path.relative_to(root)}: damaged foundation delimiters")
    for path, updated in updates.items():
        if updated != cards[path]:
            path.write_text(updated, encoding="utf-8")
            cards[path] = updated


def interface(path: Path, name: str) -> None:
    text = path.read_text(encoding="utf-8")
    fields = dict(re.findall(r'^  (\w+): "(.+)"$', text, re.M))
    if not text.startswith("interface:\n") or not fields.get("display_name"):
        raise ValueError(f"{name}: missing UI name")
    if not 25 <= len(fields.get("short_description", "")) <= 64:
        raise ValueError(f"{name}: short_description must be 25–64 characters")
    if not re.search(rf"\${name}(?![\w-])", fields.get("default_prompt", "")):
        raise ValueError(f"{name}: default_prompt must invoke ${name}")


def load_cards(root: Path = ROOT, *, sync: bool = False) -> list[Card]:
    names = {p.parent.name for p in root.glob("*/SKILL.md")}
    mismatch = names.symmetric_difference(OPERATIONS + PROTOCOLS)
    if mismatch:
        raise ValueError(f"Missing or unexpected cards: {', '.join(sorted(mismatch))}")
    foundation = (root / "foundation.md").read_text(encoding="utf-8").strip()
    block = f"{START}\n{foundation}\n{END}"
    files = {p: p.read_text(encoding="utf-8") for p in sorted(root.glob("*/SKILL.md"))}
    if sync:
        sync_foundation(root, files, block)

    cards = []
    for path, text in files.items():
        folder = path.parent
        name = folder.name
        header = re.match(rf"---\nname: {name}\ndescription: ([^\n]+)\n---\n", text)
        if not header or ": " in header[1] or " #" in header[1]:
            raise ValueError(f"{name}: use a matching slug and one plain YAML description line")
        body = text[header.end():].lstrip()
        if not body.startswith(f"# /{name}\n"):
            raise ValueError(f"{name}: skill heading disagrees with invocation")
        if body.count(START) != 1 or body.count(END) != 1 or block not in body:
            raise ValueError(f"{name}: shared practice drifted; use --sync")
        links = set(REFERENCE.findall(body))
        files_here = {p.relative_to(folder).as_posix() for p in folder.glob("references/*.md")}
        if links != files_here:
            raise ValueError(f"{name}: missing or unlinked references: {sorted(links ^ files_here)}")
        interface(folder / "agents/openai.yaml", name)
        cards.append(Card(name, header[1], body, tuple(sorted(links))))
    return cards


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sync", action="store_true", help="refresh the shared practice inside portable cards")
    args = parser.parse_args()
    try:
        cards = load_cards(sync=args.sync)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"Validated {len(cards)} cards ({len(OPERATIONS)} operations, {len(PROTOCOLS)} protocols).")


if __name__ == "__main__":
    main()
