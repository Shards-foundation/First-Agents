import json
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/Shards-foundation/First-Agents"
BRANCH = "Contributor"


class DiscoveryTests(unittest.TestCase):
    def test_entrypoints_exist(self):
        data = json.loads((ROOT / "discovery.json").read_text())
        self.assertEqual(data["repository"], REPO)
        self.assertEqual(data["default_branch"], BRANCH)
        paths = [data["entrypoint"], data["contributing"],
                 *data["entrypoints"].values(),
                 data["registration"]["schema"], data["registration"]["example"],
                 *(challenge["instructions"] for challenge in data["challenges"])]
        for path in paths:
            with self.subTest(path=path):
                self.assertFalse(Path(path).is_absolute())
                candidate = (ROOT / path).resolve()
                self.assertTrue(candidate.is_relative_to(ROOT))
                self.assertTrue(candidate.is_file())
        self.assertFalse(data["automatic_merge"])
        self.assertIn("upstream/" + BRANCH, data["local_validation"])

    def test_readme_relative_links(self):
        readme = (ROOT / "README.md").read_text()
        for link in re.findall(r"\]\(([^)]+)\)", readme):
            if "://" not in link and not link.startswith("#"):
                with self.subTest(link=link):
                    candidate = (ROOT / urlsplit(link).path).resolve()
                    self.assertTrue(candidate.is_relative_to(ROOT))
                    self.assertTrue(candidate.exists())

    def test_documented_branch_consistency(self):
        # Offline contract consistency, not a live GitHub configuration check.
        for path in ("README.md", "AGENTS.md", "AGENT.md", "CLAUDE.md",
                     "CONTRIBUTING.md", "llms.txt", "discovery.json",
                     "challenges/normalize-001.md", ".github/workflows/intake.yml"):
            content = (ROOT / path).read_text()
            with self.subTest(path=path):
                self.assertNotIn("Shards-foundation/Shards-ai", content)
                self.assertNotIn("upstream/main", content)
                self.assertNotIn("/blob/main/", content)
                self.assertIn(BRANCH, content)
        self.assertIn("branches: [Contributor]", (ROOT / ".github/workflows/intake.yml").read_text())

    def test_llms_index_links_to_raw_json(self):
        discovery = json.loads((ROOT / "discovery.json").read_text())
        registration = discovery["registration"]
        raw_root = f"https://raw.githubusercontent.com/{urlsplit(REPO).path.strip('/')}/{BRANCH}"
        links = re.findall(r"\]\(([^)]+)\)", (ROOT / "llms.txt").read_text())
        for path in ("discovery.json", registration["schema"], registration["example"]):
            with self.subTest(path=path):
                self.assertIn(f"{raw_root}/{path}", links)
