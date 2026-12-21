"""Command-line parsing for the deepeval-onboard helper script.

SKILL.md tells agents to add `--region eu` to `login` and to pass
`--project-dir` when not running from the application's folder, so those
options have to work after the command as well as before it.

Run with: python3 -m unittest discover -s tests
"""

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = (
    Path(__file__).resolve().parent.parent
    / "plugins/deepeval-onboard/skills/deepeval-onboard/scripts/deepeval_onboard.py"
)


def load_script():
    spec = importlib.util.spec_from_file_location("deepeval_onboard", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ParseOptionsTest(unittest.TestCase):
    def setUp(self):
        self.onboard = load_script()
        self.project = tempfile.mkdtemp()

    def run_main(self, command, *argv):
        """Run main() with `argv` and return the args the command received.
        The command is replaced by a recorder, so nothing touches the network."""
        received = []
        with mock.patch.object(self.onboard, f"cmd_{command.replace('-', '_')}", received.append):
            with mock.patch.object(sys, "argv", ["deepeval_onboard.py", *argv]):
                self.onboard.main()
        self.assertEqual(len(received), 1)
        return received[0]

    def test_region_after_login_as_skill_md_says(self):
        args = self.run_main("login", "--project-dir", self.project, "login", "--region", "eu")
        self.assertEqual(args.region, "eu")

    def test_region_before_login_still_works(self):
        args = self.run_main("login", "--project-dir", self.project, "--region", "eu", "login")
        self.assertEqual(args.region, "eu")

    def test_project_dir_after_command(self):
        args = self.run_main("check-key", "check-key", "--project-dir", self.project)
        self.assertEqual(args.project_dir, self.project)

    def test_api_url_after_command(self):
        args = self.run_main("verify", "verify", "--api-url", "http://localhost:8000", "--expect", "3")
        self.assertEqual(args.api_url, "http://localhost:8000")
        self.assertEqual(args.expect, 3)

    def test_value_before_command_is_not_reset_by_the_command(self):
        args = self.run_main("wait", "--project-dir", self.project, "--region", "eu", "wait")
        self.assertEqual(args.project_dir, self.project)
        self.assertEqual(args.region, "eu")

    def test_defaults_when_options_are_left_out(self):
        args = self.run_main("login", "login")
        self.assertEqual(args.project_dir, ".")
        self.assertEqual(args.region, "us")
        self.assertIsNone(args.api_url)
        self.assertEqual(args.browser, "system")

    def test_unknown_region_is_still_rejected(self):
        with mock.patch.object(sys, "stderr"):
            with self.assertRaises(SystemExit):
                self.run_main("login", "login", "--region", "asia")


if __name__ == "__main__":
    unittest.main()
