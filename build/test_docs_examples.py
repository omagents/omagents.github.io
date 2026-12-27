"""Execute documented installation commands with recording stubs, never real hosts."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
INSTALL_PAGES = [
    "install.md",
    "zh-cn-install.md",
    "ja-install.md",
    "ko-install.md",
    "tr-install.md",
]
EXPECTED_COMMANDS = [
    ("npx", ["@omagents/omagents"]),
    ("npx", ["@omagents/omagents-codex"]),
    ("dsh", ["plugin", "--profile", "web", "add", "@omagents/omagents-dsh"]),
    ("npx", ["@omagents/omagents-pi"]),
]
TOPIC_PAIRS = {
    "install": ["install", "zh-cn-install", "ja-install", "ko-install", "tr-install"],
    "hosts": ["hosts", "zh-cn-hosts", "ja-hosts", "ko-hosts", "tr-hosts"],
    "updating": ["updating", "zh-cn-updating", "ja-updating", "ko-updating", "tr-updating"],
    "skills": ["skills", "zh-cn-skills", "ja-skills", "ko-skills", "tr-skills"],
    "mcp": ["mcp", "zh-cn-mcp", "ja-mcp", "ko-mcp", "tr-mcp"],
    "parallel-jobs": [
        "parallel-jobs",
        "zh-cn-parallel-jobs",
        "ja-parallel-jobs",
        "ko-parallel-jobs",
        "tr-parallel-jobs",
    ],
    "loop-engineering": [
        "loop-engineering",
        "zh-cn-loop-engineering",
        "ja-loop-engineering",
        "ko-loop-engineering",
        "tr-loop-engineering",
    ],
    "deep-research": [
        "deep-research",
        "zh-cn-deep-research",
        "ja-deep-research",
        "ko-deep-research",
        "tr-deep-research",
    ],
    "lsp": ["lsp", "zh-cn-lsp", "ja-lsp", "ko-lsp", "tr-lsp"],
    "python-environments": [
        "python-environments",
        "zh-cn-python-environments",
        "ja-python-environments",
        "ko-python-environments",
        "tr-python-environments",
    ],
    "security": ["security", "zh-cn-security", "ja-security", "ko-security", "tr-security"],
    "development": [
        "development",
        "zh-cn-development",
        "ja-development",
        "ko-development",
        "tr-development",
    ],
    "steward": ["steward", "zh-cn-steward", "ja-steward", "ko-steward", "tr-steward"],
}


def shell_blocks(text):
    return re.findall(r"^```(?:bash|sh)\n(.*?)^```", text, re.MULTILINE | re.DOTALL)


class InstallationDocumentationTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.temp = Path(self.directory.name)
        self.record = self.temp / "calls.jsonl"
        for name in ("npx", "dsh"):
            stub = self.temp / name
            stub.write_text(
                "#!" + sys.executable + "\n"
                "import json, os, pathlib, sys\n"
                "with pathlib.Path(os.environ['DOC_TEST_RECORD']).open('a', encoding='utf-8') as f:\n"
                "    f.write(json.dumps({'tool': pathlib.Path(sys.argv[0]).name, 'args': sys.argv[1:]}) + '\\n')\n",
                encoding="utf-8",
            )
            stub.chmod(0o755)
        self.env = dict(os.environ)
        self.env["PATH"] = str(self.temp) + os.pathsep + os.environ.get("PATH", "")
        self.env["DOC_TEST_RECORD"] = str(self.record)

    def test_install_examples_execute_with_expected_commands(self):
        for page in INSTALL_PAGES:
            with self.subTest(page=page):
                text = (ROOT / "content/topics" / page).read_text(encoding="utf-8")
                blocks = [block for block in shell_blocks(text) if "npx @omagents" in block]
                self.assertEqual(len(blocks), 1, f"{page} must have one executable install block")
                self.record.unlink(missing_ok=True)
                result = subprocess.run(
                    ["sh", "-eu", "-c", blocks[0]],
                    cwd=self.temp,
                    env=self.env,
                    text=True,
                    capture_output=True,
                    timeout=10,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                calls = [
                    json.loads(line)
                    for line in self.record.read_text(encoding="utf-8").splitlines()
                ]
                observed = [(call["tool"], call["args"]) for call in calls]
                self.assertEqual(observed, EXPECTED_COMMANDS)

    def test_core_is_documented_as_an_automatic_dependency(self):
        for page in INSTALL_PAGES:
            with self.subTest(page=page):
                text = (ROOT / "content/topics" / page).read_text(encoding="utf-8")
                self.assertIn("@omagents/core", text)
                self.assertNotRegex(text, r"(?:npx|dsh[^\n]*add)\s+@omagents/core\b")

    def test_every_topic_exists_in_all_five_languages(self):
        topics = ROOT / "content/topics"
        for canonical, variants in TOPIC_PAIRS.items():
            for slug in variants:
                with self.subTest(canonical=canonical, slug=slug):
                    path = topics / f"{slug}.md"
                    self.assertTrue(path.is_file(), f"missing {path}")
                    text = path.read_text(encoding="utf-8")
                    self.assertTrue(text.startswith("+++\n"), slug)
                    frontmatter = text.split("+++", 2)[1]
                    self.assertIn("title = ", frontmatter)
                    self.assertIn("description = ", frontmatter)

    def test_topic_bodies_do_not_start_with_h1_headings(self):
        topics = ROOT / "content/topics"
        for path in sorted(topics.glob("*.md")):
            if path.name in {"_index.md", "zh-cn.md", "ja.md", "ko.md", "tr.md"}:
                continue
            with self.subTest(page=path.name):
                in_fence = False
                headings = []
                for line in path.read_text(encoding="utf-8").splitlines():
                    if line.startswith("```"):
                        in_fence = not in_fence
                        continue
                    if not in_fence and line.startswith("# "):
                        headings.append(line)
                self.assertEqual(headings, [], f"{path.name} has a top-level H1")

    def test_topic_h2_structure_matches_across_languages(self):
        topics = ROOT / "content/topics"
        for canonical, variants in TOPIC_PAIRS.items():
            counts = {}
            for slug in variants:
                text = (topics / f"{slug}.md").read_text(encoding="utf-8")
                body = text.split("+++", 2)[2]
                in_fence = False
                h2_count = 0
                for line in body.splitlines():
                    if line.startswith("```"):
                        in_fence = not in_fence
                        continue
                    if not in_fence and line.startswith("## "):
                        h2_count += 1
                counts[slug] = h2_count
            with self.subTest(canonical=canonical):
                self.assertGreater(counts[canonical], 0, f"{canonical} must have at least one H2")
                self.assertEqual(
                    len(set(counts.values())),
                    1,
                    f"H2 count mismatch across languages for {canonical}: {counts}",
                )

    def test_homepages_have_localized_descriptions_and_no_legacy_keys(self):
        homes = [
            ROOT / "content/_index.md",
            ROOT / "content/zh-cn/_index.md",
            ROOT / "content/ja/_index.md",
            ROOT / "content/ko/_index.md",
            ROOT / "content/tr/_index.md",
        ]
        for home in homes:
            with self.subTest(home=str(home.relative_to(ROOT))):
                text = home.read_text(encoding="utf-8")
                self.assertIn("description = ", text)
                self.assertIn("[extra.hosts_runtime]", text)
                self.assertNotIn("kubernetes", text)


if __name__ == "__main__":
    unittest.main()
