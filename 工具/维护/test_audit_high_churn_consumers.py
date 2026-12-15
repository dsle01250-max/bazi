#!/usr/bin/env python3
"""Regression tests for UTF-8 path handling and dynamic-reader classification."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("audit_high_churn_consumers.py")


class ConsumerAuditRegressionTests(unittest.TestCase):
    def make_repo(self, root):
        def write(path, content):
            target = root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

        write("research-log.md", "[Codex] 2026-12-15 (test续)\n")
        write("状态.md", "# 状态\n")
        write("凭证/研究资产迁移接续_chatgpt.md", "# 迁移\n")
        write("协作看板_多智能体.md", "# 看板\n")
        write("AGENTS.md", "# AGENTS\n")
        write("CLAUDE.md", "Read research-log.md and 状态.md\n")
        write(
            "工具/reader.py",
            "import os\n"
            "with open('research-log.md', encoding='utf-8') as f: data=f.read()\n"
            "for root, dirs, files in os.walk('凭证'): pass\n",
        )
        write(
            "工具/direct_reader.py",
            "from pathlib import Path\n"
            "Path('状态.md').read_text(encoding='utf-8')\n",
        )
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        subprocess.run(["git", "config", "user.email", "test@example.invalid"], cwd=root, check=True)
        subprocess.run(["git", "config", "user.name", "Audit Test"], cwd=root, check=True)
        subprocess.run(["git", "add", "-A"], cwd=root, check=True)
        subprocess.run(["git", "commit", "-qm", "fixture"], cwd=root, check=True)
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()

    def test_utf8_paths_and_dynamic_reader_classification(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sha = self.make_repo(root)
            result = subprocess.run(
                [sys.executable, str(SCRIPT), sha],
                cwd=root, text=True, encoding="utf-8",
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True,
            )
            self.assertIn("CONSUMER research-log.md code 工具/reader.py", result.stdout)
            self.assertIn("CONSUMER 状态.md code 工具/direct_reader.py", result.stdout)
            self.assertIn('DYNAMIC_READER_CANDIDATES ["工具/reader.py"]', result.stdout)
            self.assertNotIn("工具/direct_reader.py", result.stdout.split("DYNAMIC_READER_CANDIDATES ", 1)[1].splitlines()[0])

    def test_audit_script_is_excluded_from_its_own_consumers(self):
        source = SCRIPT.read_text(encoding="utf-8")
        self.assertIn('"工具/维护/audit_high_churn_consumers.py"', source)


if __name__ == "__main__":
    unittest.main()
