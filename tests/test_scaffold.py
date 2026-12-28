"""Offline checks for the initial repository structure (not agent functionality)."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ScaffoldTests(unittest.TestCase):
    def test_required_agent_packages(self):
        names = ("master_agent", "profile_agent", "discovery_agent", "matching_agent",
                 "cv_agent", "cover_letter_agent", "application_agent", "quality_agent",
                 "tracking_agent")
        for name in names:
            with self.subTest(agent=name):
                self.assertTrue((ROOT / "agents" / name / "__init__.py").is_file())
                self.assertTrue((ROOT / "agents" / name / "README.md").is_file())

    def test_private_defaults(self):
        policies = (ROOT / "config/policies.yaml").read_text(encoding="utf-8")
        for setting in ("dry_run: true", "require_per_application_approval: true",
                        "allow_live_submission: false", "allow_live_email_send: false"):
            self.assertIn(setting, policies)
        self.assertIn("runtime_data/", (ROOT / ".gitignore").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
