import re
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from build_agents import build
from validate_skill_contracts import END, ROOT, START, sync_foundation


class PortableCards(unittest.TestCase):
    def test_existing_agent_directory_is_not_overwritten(self):
        with TemporaryDirectory() as folder:
            local = Path(folder) / "oh-aim.md"
            local.write_text("Locally maintained behavior")
            with self.assertRaises(FileExistsError):
                build("omp", Path(folder))
            self.assertEqual(local.read_text(), "Locally maintained behavior")
            self.assertEqual(list(Path(folder).iterdir()), [local])

    def test_reasoning_agents_cannot_edit_run_or_delegate(self):
        with TemporaryDirectory() as folder:
            for host, delegate in (("omp", "task"), ("claude", "agent")):
                package = Path(folder) / host
                build(host, package)
                operational = {"write", "edit", "bash", delegate}
                for name in ("problem-space", "problem-statement", "solution-space", "execute"):
                    with self.subTest(host=host, name=name):
                        header = (package / f"oh-{name}.md").read_text().split("\n---\n", 1)[0]
                        tools = re.search(r"^tools: (.+)$", header, re.M)
                        self.assertIsNotNone(tools)
                        granted = operational.intersection(re.split(r",\s*", tools[1].lower()))
                        self.assertEqual(granted, operational if name == "execute" else set())

    def test_detached_agents_can_open_their_own_references(self):
        with TemporaryDirectory() as folder:
            for host in ("omp", "claude"):
                package = Path(folder) / host
                build(host, package)
                for reference in ROOT.glob("*/references/*.md"):
                    name = reference.parent.parent.name
                    agent = package / f"oh-{name}.md"
                    links = re.findall(r"\]\((references/[^)]+)\)", agent.read_text())
                    targets = [(agent.parent / link).resolve() for link in links]
                    self.assertTrue(all(p.is_relative_to(package.resolve()) for p in targets))
                    self.assertIn(reference.read_bytes(), [p.read_bytes() for p in targets], agent)

    def test_broken_delimiter_does_not_destroy_author_edits(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            originals = {root / "a.md": "Edited locally", root / "b.md": START + "\nMore local work"}
            for path, text in originals.items():
                path.write_text(text)
            with self.assertRaises(ValueError):
                sync_foundation(root, originals.copy(), f"{START}\nShared\n{END}")
            self.assertEqual({p: p.read_text() for p in originals}, originals)


if __name__ == "__main__":
    unittest.main()
