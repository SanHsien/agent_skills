"""Contract tests for this fork's maintenance tooling and skill structure."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class ForkContractTest(unittest.TestCase):
    def test_socratic_tutor_skill_exists_and_is_nonempty(self) -> None:
        skill = ROOT / "socratic-tutor" / "SKILL.md"
        self.assertTrue(skill.is_file())
        self.assertGreater(len(skill.read_text(encoding="utf-8").strip()), 100)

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

    def test_governance_files_and_no_upstream_pr_rule_present(self) -> None:
        required = [
            "AGENTS.md",
            "FORK.md",
            "NOTICE.md",
            "ROADMAP.md",
            "SECURITY.md",
            "REVIEW.md",
            "README.md",
            "README.en.md",
            "CONTRIBUTING.md",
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
