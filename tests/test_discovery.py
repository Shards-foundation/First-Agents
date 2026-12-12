import json
from pathlib import Path
import re
import subprocess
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

    def test_markdown_relative_links(self):
        documents = subprocess.check_output(
            ["git", "ls-files", "--", "*.md"], cwd=ROOT, text=True
        ).splitlines()
        self.assertIn("humans/README.md", documents)
        for path in documents:
            document = ROOT / path
            for link in re.findall(r"\]\(([^)]+)\)", document.read_text()):
                target = urlsplit(link)
                if target.scheme or target.netloc or not target.path:
                    continue
                with self.subTest(document=path, link=link):
                    candidate = (document.parent / target.path).resolve()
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
        index = re.sub(r"<!--.*?(?:-->|\Z)", "", (ROOT / "llms.txt").read_text(), flags=re.S)
        section = index.partition("\n## Machine interfaces\n")[2].partition("\n## ")[0]
        links = re.findall(r"^- \[([^\]\n]+)\]\(([^)\n]+)\)", section, flags=re.M)
        expected = {
            "Discovery metadata": "discovery.json",
            "Agent schema": registration["schema"],
            "Example manifest": registration["example"],
        }
        for label, path in expected.items():
            with self.subTest(label=label):
                destinations = [url for name, url in links if name == label]
                self.assertEqual(destinations, [f"{raw_root}/{path}"])
