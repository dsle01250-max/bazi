import hashlib
import subprocess
import tempfile
import unittest
from pathlib import Path

from research_handoff_codex import GZ_ACTIVE, TX_ACTIVE, TX_DIR, HandoffError, inspect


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

    def capsule(self, branch="codex/triangulation"):
        return f"""# Rolling
- schema：rolling-continuity/v1
- 状态：ACTIVE
- 分支：`{branch}`
- 当前研究节点：测试
## 当前研究目标
复装原生输出
## 最近完成的实际操作
已查原文
## 已确认结果与证据等级
仅条件复算
## 未决问题与竞争解释
缺时标
## 已完成事项（禁止重复）
不重算
## 下一步唯一动作
核对原图
## 关键资产（按需读取）
- 原始输入：`原始证据/输入.bin`
"""

    def test_rolling_state_uses_index_then_commit_not_live_files(self):
        self.complete()
        self.write(GZ_ACTIVE, self.capsule("chatgpt/astrology-lineage"))
        payload = b"\x00\xff\r\n"
        asset = self.root / "原始证据/输入.bin"
        asset.write_bytes(payload)
        gz = self.commit()
        self.write(TX_ACTIVE, self.capsule())
        self.run_git("add", TX_ACTIVE)
        self.write(TX_ACTIVE, "unstaged")
        result = inspect(self.root, staged=True)
        self.assertEqual(result["snapshot"], self.run_git("write-tree"))
        self.assertEqual(result["branch"], "codex/triangulation")
        self.assertEqual(result["assets"][0]["sha256"], hashlib.sha256(payload).hexdigest())
        self.assertEqual(inspect(self.root)["state_file"], GZ_ACTIVE)
        self.write(TX_ACTIVE, self.capsule())
        first = self.commit()
        self.write(TX_ACTIVE, self.capsule().replace("核对原图", "检查时标"))
        self.commit()
        self.assertEqual(inspect(self.root)["next_action"], "检查时标")
        self.assertEqual(inspect(self.root, first)["next_action"], "核对原图")
        self.assertEqual(inspect(self.root, gz)["branch"], "chatgpt/astrology-lineage")

    def test_tx_does_not_fall_back_to_inherited_gz(self):
        self.complete()
        self.write(TX_DIR + "README.md", "TX")
        self.commit()
        with self.assertRaisesRegex(HandoffError, "不回退"):
            inspect(self.root)

    def test_rolling_rejects_broken_state_and_missing_asset(self):
        self.write("原始证据/输入.bin", "source")
        body = self.capsule()
        for invalid, reason in (
            (self.capsule("chatgpt/astrology-lineage"), "分支"),
            (body.replace("核对原图", "   "), "下一步"),
            (body + "## 下一步唯一动作\n再查\n", "重复"),
            (body.replace("输入.bin", "不存在.bin"), "关键资产缺失"),
        ):
            with self.subTest(reason=reason):
                self.write(TX_ACTIVE, invalid)
                self.commit()
                with self.assertRaisesRegex(HandoffError, reason):
                    inspect(self.root)
        self.write(TX_ACTIVE, body)
        self.write("原始证据/输入.bin", "")
        self.commit()
        with self.assertRaisesRegex(HandoffError, "空资产"):
            inspect(self.root)

    def test_new_receipt_blocked_without_invalidating_archive(self):
        self.write("凭证/三线交叉_TX011转012_旧_codex.md", "archive")
        self.write("原始证据/输入.bin", "source")
        self.write(TX_ACTIVE, self.capsule())
        self.commit()
        self.assertEqual(inspect(self.root, staged=True)["state_file"], TX_ACTIVE)
        self.write("凭证/三线交叉_TX012转013_新_codex.md", "duplicate")
        self.run_git("add", "凭证")
        with self.assertRaisesRegex(HandoffError, "逐轮"):
            inspect(self.root, staged=True)

    def test_research_change_needs_staged_state_not_worktree_edit(self):
        self.write("原始证据/输入.bin", "source")
        self.write(TX_ACTIVE, self.capsule())
        self.commit()
        self.write(TX_DIR + "TX099/actual.json", "{}")
        self.run_git("add", TX_DIR)
        self.write(TX_ACTIVE, self.capsule().replace("核对原图", "重查零点"))
        with self.assertRaisesRegex(HandoffError, "未同步暂存"):
            inspect(self.root, staged=True)
        self.run_git("add", TX_ACTIVE)
        self.assertEqual(inspect(self.root, staged=True)["next_action"], "重查零点")
