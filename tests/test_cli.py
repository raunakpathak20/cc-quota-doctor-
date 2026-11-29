import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from make_sample import make


REPO_ROOT = Path(__file__).resolve().parents[1]


class CLITests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.home = self.base / "maison-é"
        self.projects = self.home / ".claude" / "projects"
        make(str(self.projects), str(self.home))

    def run_cli(self, *arguments, projects=None):
        return subprocess.run(
            [
                sys.executable, "-m", "cc_quota_doctor",
                "--home", str(self.home),
                "--projects-dir", str(self.projects if projects is None else projects),
                *arguments,
            ],
            cwd=REPO_ROOT,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            capture_output=True,
            encoding="utf-8",
            timeout=10,
        )

    def test_missing_projects_directory_sets_exit_code_and_stderr(self):
        missing = self.base / "missing"
        result = self.run_cli(projects=missing)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertIn("No transcripts at", result.stderr)
        self.assertIn(str(missing), result.stderr)

    def test_json_writes_a_report_to_stdout(self):
        result = self.run_cli("--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        report = json.loads(result.stdout)
        self.assertEqual(len(report["sessions"]), 2)
        self.assertEqual(report["idle_rebuilds"]["count"], 1)

    def test_out_writes_utf8_instead_of_stdout(self):
        path = self.base / "usage report.txt"
        result = self.run_cli("--out", str(path))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertIn(str(self.home), path.read_text(encoding="utf-8"))

    def test_share_emits_an_anonymized_report(self):
        result = self.run_cli("--share")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["format"], "cc-quota-doctor-share/1")
        self.assertEqual(report["projects"][0]["label"], "Project A")
        for private in (str(self.home), "maison-é", "webapp", "tiny", "aaaaaaaa", "cat big.log"):
            with self.subTest(private=private):
                self.assertNotIn(private, result.stdout)
