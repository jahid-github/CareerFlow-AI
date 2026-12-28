"""Offline checks for the initial repository structure (not agent functionality)."""
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ScaffoldTests(unittest.TestCase):
    def test_required_agent_packages(self):
        names = ("master_agent", "profile_agent", "discovery_agent", "matching_agent",
                 "cv_agent", "cover_letter_agent", "application_agent", "quality_agent",
                 "tracking_agent", "history_verification_agent")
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

    def test_mcp_disabled_by_default(self):
        registry = json.loads((ROOT / "config/mcp_servers.json").read_text(encoding="utf-8"))
        self.assertFalse(registry["enabled"])
        self.assertTrue(registry["default_deny"])
        self.assertFalse(registry["allow_remote_private_data"])
        expected = {"github", "playwright", "filesystem", "gmail", "google_drive", "careerflow"}
        self.assertEqual({server["id"] for server in registry["servers"]}, expected)
        for server in registry["servers"]:
            with self.subTest(server=server["id"]):
                self.assertFalse(server["enabled"])
                self.assertFalse(server["allow_side_effects"])
                self.assertEqual(server["allowed_external_tools"], [])
                self.assertTrue((ROOT / "integrations/mcp/servers" / server["id"] / "README.md").is_file())
        for component in ("client", "registry", "gateway"):
            self.assertTrue((ROOT / "integrations/mcp" / component / "README.md").is_file())

    def test_weekly_history_requirements(self):
        schedule = json.loads((ROOT / "config/weekly_application.json").read_text(encoding="utf-8"))
        self.assertFalse(schedule["schedule_enabled"])
        self.assertIsNone(schedule["weekday"])
        self.assertIsNone(schedule["local_time"])
        self.assertEqual(schedule["cadence"], "weekly")
        self.assertEqual(schedule["mode"], "batch")
        self.assertEqual(schedule["max_batches_per_local_week"], 1)
        self.assertTrue(schedule["require_history_check_before_drafting"])
        self.assertTrue(schedule["require_history_recheck_before_submission"])
        self.assertTrue(schedule["block_previously_submitted_across_all_weeks"])
        self.assertTrue(schedule["require_approval_per_vacancy"])
        self.assertEqual(schedule["uncertain_submission_outcome"], "manual_reconciliation")
        self.assertFalse(schedule["submit_outside_configured_batch"])
        self.assertTrue((ROOT / "docs/weekly-application-policy.md").is_file())


if __name__ == "__main__":
    unittest.main()
