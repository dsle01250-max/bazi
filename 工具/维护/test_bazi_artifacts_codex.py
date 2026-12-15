"""No real API calls, including in the positive DELETE test."""
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

import bazi_artifacts_codex as tool


def fixture(key=42, head="a" * 40):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("acceptance-report.json", json.dumps({"head": head, "status": "PASS", "failed": 0}))
    data = buf.getvalue()
    run = dict(id=key + 10, workflow_id=439533417, run_number=245, run_attempt=1, path=tool.WORKFLOW,
               head_branch=tool.BRANCH, head_sha="a" * 40, event="push", status="completed", conclusion="success")
    item = dict(id=key, name="research-acceptance-" + run["head_sha"], size_in_bytes=len(data),
                expired=False, digest="sha256:" + tool.sha(data), created_at="2026-12-07T00:00:00Z",
                expires_at="2099-01-01T00:00:00Z", run=run, keep=[], workflow_blob=tool.STANDARD)
    return item, data


class Safety(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = Path(tmp.name)
        self.item, self.data = fixture()
        self.zip = self.store / "42.zip"
        # The only subprocess in this test suite is mocked, never gh or Git.
        mocked = patch.object(tool.subprocess, "run", side_effect=AssertionError("unexpected process"))
        self.process = mocked.start()
        self.addCleanup(mocked.stop)

    def test_real_dry_run_path_only_calls_get(self):
        self.process.side_effect = None
        self.process.return_value.returncode = 0
        self.process.return_value.stdout = b'{"total_count":0,"artifacts":[],"workflow_runs":[]}'
        self.assertFalse(tool.pages("a", None))
        self.assertFalse(tool.pages("r", None))
        for call in self.process.call_args_list:
            self.assertIn("GET", call.args[0])
            self.assertNotIn("DELETE", call.args[0])

    def test_no_flags_default_to_audit(self):
        with patch.object(tool.sys, "argv", ["prog"]), patch.object(tool, "audit") as audit, \
             patch.object(tool.subprocess, "check_output", return_value="."), patch.object(tool, "report"):
            tool.main()
            audit.assert_called_once_with(None)

    def test_incomplete_or_duplicate_pages_stop(self):
        for values in [[{"id": 1}], [{"id": 2}, {"id": 2}]]:
            with patch.object(tool, "get", return_value={"total_count": 2, "artifacts": values}):
                with self.assertRaises(ValueError):
                    tool.pages("a", None)

    def test_protections(self):
        self.assertFalse(tool.reasons(self.item, tool.STANDARD))
        self.assertTrue(tool.reasons(self.item, "other"))
        for changes in [{"expired": True}, {"id": 16656765866}, {"id": 15713132874},
                        {"name": "bazi-complete-repository-backup"},
                        {"name": "research-acceptance-diagnostics-42"}, {"digest": None}]:
            self.assertTrue(tool.reasons({**self.item, **changes}, tool.STANDARD))
        for changes in [{"id": 47096793690}, {"event": "pull_request"}, {"run_attempt": 2},
                        {"conclusion": "failure"}, {"head_branch": "main"}, {"workflow_id": 0}]:
            row = dict(self.item, run={**self.item["run"], **changes})
            self.assertTrue(tool.reasons(row, tool.STANDARD))

    def test_wrong_repo_or_batch_refused(self):
        with self.assertRaisesRegex(ValueError, "Batch differs"):
            tool.classify([self.item])
        with patch.object(tool, "get", return_value=dict(id=1, full_name=tool.REPO, archived=False)):
            with self.assertRaisesRegex(ValueError, "Wrong repository"):
                tool.repo_check()

    def test_plan_pinning_and_ids(self):
        plan = dict(source="live-gh", repository=tool.REPO, repository_id=tool.REPO_ID,
                    batch=tool.BATCH, items=[self.item])
        data = tool.encode(plan)
        with patch.object(tool, "classify", return_value=[self.item]):
            self.assertEqual(tool.select(data, tool.sha(data), [42]), [self.item])
            for ids in ([], [1], [42, 42], list(range(tool.MAX_BATCH + 1))):
                with self.assertRaises(ValueError):
                    tool.select(data, tool.sha(data), ids)
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                tool.select(data + b" ", tool.sha(data), [42])
            saved = tool.encode(dict(plan, source="offline-read-only"))
            with self.assertRaisesRegex(ValueError, "live"):
                tool.select(saved, tool.sha(saved), [42])

    def test_backup_hash_report_and_crc(self):
        with patch.object(tool, "repo_check"), patch.object(tool, "recheck"), \
             patch.object(tool, "gh", return_value=self.data) as api:
            tool.batch([self.item], self.store, "plan")
            api.assert_called_once_with("/actions/artifacts/42/zip")
        self.zip.write_bytes(b"wrong")
        with self.assertRaisesRegex(ValueError, "backup"):
            tool.check_zip(self.zip, self.item)
        item, wrong = fixture(head="b" * 40)
        self.zip.write_bytes(wrong)
        with self.assertRaisesRegex(ValueError, "Wrong commit"):
            tool.check_zip(self.zip, item)

    def test_all_backups_required_before_first_delete(self):
        self.zip.write_bytes(self.data)
        with patch.object(tool, "repo_check"), patch.object(tool, "recheck"), patch.object(tool, "gh") as api:
            with self.assertRaisesRegex(ValueError, "backup"):
                tool.batch([self.item, fixture(43)[0]], self.store, "plan", True)
            api.assert_not_called()

    def test_tty_and_final_live_check(self):
        self.zip.write_bytes(self.data)
        with patch.object(tool, "repo_check"), patch.object(tool, "recheck") as check, \
             patch.object(tool, "gh") as api, patch.object(tool.sys.stdin, "isatty", return_value=False):
            with self.assertRaisesRegex(ValueError, "Confirmation"):
                tool.batch([self.item], self.store, "plan", True)
            check.side_effect = [None, ValueError("changed")]
            with patch.object(tool, "confirm"), self.assertRaisesRegex(ValueError, "changed"):
                tool.batch([self.item], self.store, "plan", True)
            api.assert_not_called()

    def test_only_exact_endpoint_and_204(self):
        with self.assertRaises(ValueError):
            tool.gh("/actions/runs/42", delete=True)
        self.process.side_effect = None
        self.process.return_value.returncode = 0
        self.process.return_value.stdout = b"HTTP/2.0 200 OK"
        with self.assertRaisesRegex(ValueError, "204"):
            tool.gh("/actions/artifacts/42", delete=True)
        self.process.reset_mock()
        self.process.return_value.stdout = b"HTTP/2.0 204 No Content\r\n"
        self.zip.write_bytes(self.data)
        with patch.object(tool, "confirm"), patch.object(tool, "recheck"), \
             patch.object(tool, "repo_check"), patch.object(tool.time, "sleep"):
            tool.batch([self.item], self.store, "plan", True)
        self.process.assert_called_once()
        self.assertEqual(self.process.call_args.args[0], [
            "gh", "api", "--hostname", "github.com", "--method", "DELETE", "--include",
            "repos/dsle01250-max/bazi/actions/artifacts/42"])
        states = (self.store / "deletions.jsonl").read_text().splitlines()
        self.assertEqual([json.loads(x)["state"] for x in states], ["request", "http-204"])


if __name__ == "__main__":
    unittest.main()
