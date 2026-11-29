import json
import os
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from cc_quota_doctor.core import analyze
from make_sample import asst, rec


class SubagentDetectionTests(unittest.TestCase):
    def test_each_subagent_marker_is_detected_independently(self):
        cases = (
            ("sidechain flag", "session.jsonl", {"isSidechain": True}),
            ("subagents folder", os.sep.join(("subagents", "session.jsonl")), {}),
            ("agent filename", "agent-example.jsonl", {}),
        )
        for label, relative_path, flags in cases:
            with self.subTest(marker=label), tempfile.TemporaryDirectory() as tmp:
                project = Path(tmp) / "example"
                path = project / relative_path
                path.parent.mkdir(parents=True)
                timestamp = datetime(2026, 10, 12, tzinfo=timezone.utc)
                message = rec("session", str(project), timestamp, "assistant",
                              asst(1, 7, 11, 13, 17), **flags)
                path.write_text(json.dumps(message) + "\n", encoding="utf-8")

                stats = analyze(tmp)["sessions"]["session"]["stats"]
                expected = {"input": 7, "output": 11, "cache_write": 13, "cache_read": 17, "turns": 1}
                for counter, amount in expected.items():
                    self.assertEqual(stats[counter], 0, counter)
                    self.assertEqual(stats["sub_" + counter], amount, counter)
