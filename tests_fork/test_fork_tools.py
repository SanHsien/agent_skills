"""Contract tests for this fork's maintenance tooling and skill structure."""

from __future__ import annotations

import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_tool(name: str):
    path = ROOT / "tools" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ForkContractTest(unittest.TestCase):
    def test_socratic_tutor_skill_exists_and_is_nonempty(self) -> None:
        skill = ROOT / "socratic-tutor" / "SKILL.md"
        self.assertTrue(skill.is_file())
        text = skill.read_text(encoding="utf-8")
        self.assertGreater(len(text.strip()), 100)
        match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---", text)
        self.assertIsNotNone(match, "missing or unclosed YAML frontmatter in socratic-tutor/SKILL.md")
        frontmatter = match.group(1)
        self.assertIn('name: "socratic-tutor"', frontmatter)
        self.assertIn("description:", frontmatter)

    def test_workflows_target_master_branch(self) -> None:
        for name in ("ci.yml", "codeql.yml", "upstream-check.yml"):
            text = (ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8")
            self.assertIn("master", text, f"{name} must target master branch")
            self.assertNotRegex(text, r"branches:\s*\[\s*\"?main\"?\s*\]", f"{name} must not target main")

    def test_upstream_baseline_has_required_watermarks_on_master(self) -> None:
        data = json.loads((ROOT / "tools" / "upstream_baseline.json").read_text(encoding="utf-8"))
        for key in (
            "repo",
            "branch",
            "reviewed_through",
            "reviewed_date",
            "reviewed_pr_through",
            "reviewed_issue_through",
            "decision_log",
        ):
            self.assertIn(key, data)
        self.assertEqual(data["branch"], "master")
        self.assertRegex(str(data["reviewed_through"]), r"^[0-9a-fA-F]{40}$")
        self.assertTrue((ROOT / data["decision_log"]).is_file())

    def test_check_links_accepts_valid_and_flags_missing_or_escaping(self) -> None:
        mod = _load_tool("check_links")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "target.md").write_text("# Target\n", encoding="utf-8")
            good = root / "good.md"
            good.write_text(
                "[ok](target.md) [ext](https://example.com) [sec](#h)\n"
                "```markdown\n[fake](missing.md)\n```\n",
                encoding="utf-8",
            )
            self.assertEqual(mod.check_document(good, root), [])
            bad = root / "bad.md"
            bad.write_text("[miss](none.md) [esc](../out.md) ![img](nope.png)\n", encoding="utf-8")
            problems = mod.check_document(bad, root)
            self.assertEqual(len(problems), 3)

    def test_check_links_main_passes_on_valid_temp_repo(self) -> None:
        mod = _load_tool("check_links")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("[ref](other.md)\n", encoding="utf-8")
            (root / "other.md").write_text("# Other\n", encoding="utf-8")
            self.assertEqual(mod.main(root), 0)

    def test_check_divergence_enforces_exact_registry_and_5_columns(self) -> None:
        mod = _load_tool("check_divergence")
        missing, stale = mod.compare({"a.py", "b.py"}, {"b.py", "c.py"})
        self.assertEqual(missing, {"a.py"})
        self.assertEqual(stale, {"c.py"})
        good_doc = "| `a.py` | 1 | 2 | 3 | 4 |\n"
        self.assertEqual(mod.malformed_rows(good_doc), [])
        bad_doc = "| `a.py` | 1 | 2 | 3 |\n"
        self.assertEqual(len(mod.malformed_rows(bad_doc)), 1)

    def test_governance_files_and_no_upstream_pr_rule_present(self) -> None:
        required = [
            "AGENTS.md",
            "FORK.md",
            "NOTICE.md",
            "ROADMAP.md",
            "SECURITY.md",
            "REVIEW.md",
            "CODE_OF_CONDUCT.md",
            "README.md",
            "README.en.md",
            "CONTRIBUTING.md",
            ".gitattributes",
            ".editorconfig",
            "pyproject.toml",
            ".github/ISSUE_TEMPLATE/config.yml",
            ".github/pull_request_template.md",
            "tools/check_divergence.py",
            "docs/DECISIONS.md",
            "docs/DEVELOPMENT.md",
            "docs/UPSTREAM.md",
            "docs/DIVERGENCE.md",
            ".cursor/rules/no-upstream-pr.mdc",
        ]
        for rel in required:
            self.assertTrue((ROOT / rel).is_file(), f"missing {rel}")
        rule = (ROOT / ".cursor" / "rules" / "no-upstream-pr.mdc").read_text(encoding="utf-8")
        self.assertIn("SanHsien/agent_skills", rule)


if __name__ == "__main__":
    unittest.main()
