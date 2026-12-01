import subprocess
import tempfile
import unittest
from pathlib import Path

from research_handoff_codex import HandoffError, inspect


class HandoffTests(unittest.TestCase):
    state = "研究整理/GZ396_状态与日志增量_chatgpt.md"
    receipt = "凭证/GZ396转GZ397_宿序_chatgpt.md"
    evidence = "原始证据/GZ396_底表_chatgpt.md"
    analysis = "研究整理/GZ396_对照_chatgpt.md"

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.run_git("init", "-q")
        self.write("状态.md", "[ChatGPT-Web GZ373] old")
        self.commit()

    def run_git(self, *args):
        return subprocess.check_output(
            ["git", "-C", str(self.root), *args],
            encoding="utf-8", stderr=subprocess.PIPE
        ).strip()

    def write(self, path, content):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content, encoding="utf-8")

    def commit(self):
        self.run_git("add", "--all")
        self.run_git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                     "commit", "--no-gpg-sign", "-qm", "fixture")
        return self.run_git("rev-parse", "HEAD")

    def complete(self, status_path=None):
        self.write(self.state, "# GZ396 状态与日志增量\n" + (status_path or self.receipt))
        self.write(self.evidence, "evidence")
        self.write(self.analysis, "analysis")
        self.write(self.receipt, "handoff")
        return self.commit()

    def test_legacy_snapshot_is_distinct(self):
        self.assertIsNone(inspect(self.root))

    def test_uses_committed_artifacts_instead_of_stale_root(self):
        snapshot = self.complete()
        self.write(self.receipt, "")
        actual = inspect(self.root, snapshot)
        self.assertEqual((actual["round"], actual["next_round"], actual["receipt"]),
                         ("GZ396", "GZ397", self.receipt))
        self.assertIsNone(actual["warning"])

    def test_legacy_directory_alias_resolves_only_to_existing_file(self):
        self.complete(self.receipt.replace("凭证/", "接续凭证/"))
        actual = inspect(self.root)
        self.assertEqual(actual["receipt"], self.receipt)
        self.assertTrue(actual["warning"])

    def test_missing_or_wrong_receipt_fails(self):
        self.complete(self.receipt.replace("GZ397", "GZ398"))
        with self.assertRaisesRegex(HandoffError, "接续凭证不匹配"):
            inspect(self.root)

    def test_memo_format_accepts_codex_evidence_and_finds_unique_receipt(self):
        self.write(self.state, "# GZ396 增量\n继续 GZ397")
        self.write(self.receipt, "handoff")
        codex_evidence = self.evidence.replace("_chatgpt.md", "_codex.md")
        self.write(codex_evidence, "evidence")
        self.write("备忘/增量备忘_20261201_GZ396_实验_chatgpt.md", "analysis")
        self.write("实验/GZ396_实验_chatgpt.js", "console.log('fixture')")
        self.commit()
        actual = inspect(self.root)
        self.assertEqual(actual["receipt"], self.receipt)
        self.assertEqual(actual["evidence"], [codex_evidence])
        self.assertTrue(actual["analysis"][0].startswith("备忘/"))
        self.assertEqual(len(actual["experiments"]), 1)

    def test_duplicate_receipts_are_ambiguous(self):
        self.complete()
        self.write("凭证/GZ396转GZ397_另一凭证_chatgpt.md", "second")
        self.commit()
        with self.assertRaisesRegex(HandoffError, "唯一接续凭证"):
            inspect(self.root)

    def test_empty_analysis_fails(self):
        self.complete()
        self.write(self.analysis, "")
        self.commit()
        with self.assertRaisesRegex(HandoffError, "空交付"):
            inspect(self.root)

    def test_newer_round_in_progress_is_not_reported_as_closed(self):
        self.complete()
        self.write("原始证据/GZ397_底表_chatgpt.md", "in progress")
        self.commit()
        with self.assertRaisesRegex(HandoffError, "GZ397"):
            inspect(self.root)

    def test_invalid_ref_fails(self):
        with self.assertRaises(HandoffError):
            inspect(self.root, "no-such-ref")
