"""Read the TX or GZ rolling state from one Git snapshot, or a legacy GZ receipt."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TX_DIR = "研究整理/三线交叉_codex/"
TX_ACTIVE = TX_DIR + "ACTIVE_RESEARCH_STATE_codex.md"
GZ_ACTIVE = "研究整理/ACTIVE_RESEARCH_STATE_chatgpt.md"
SECTIONS = ("当前研究目标", "最近完成的实际操作", "已确认结果与证据等级",
            "未决问题与竞争解释", "已完成事项（禁止重复）", "下一步唯一动作", "关键资产（按需读取）")
PREFIX = re.compile(r"^(?:(?:研究整理|原始证据|凭证|实验)/|备忘/增量备忘_\d{8}_)"
                    r"GZ(\d+)(?=[_转])")
STATE = re.compile(r"^研究整理/(GZ\d+)_状态(?:与)?日志增量_chatgpt\.md$")
NEXT = re.compile(r"^凭证/(GZ\d+)转(GZ\d+)_.+_chatgpt\.md$")
RECEIPT = re.compile(r"(?:接续凭证/|凭证/)(GZ\d+转GZ\d+_[^\s。；]+?_chatgpt\.md)")


class HandoffError(ValueError):
    pass


def git_bytes(root, *args):
    result = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    if result.returncode:
        raise HandoffError(result.stderr.decode("utf-8", "replace").strip() or f"Git failed: {args[0]}")
    return result.stdout


def git(root, *args):
    return git_bytes(root, *args).decode("utf-8")


def inspect_rolling(root, snapshot, files, state, branch):
    body = git(root, "show", f"{snapshot}:{state}")

    def field(key):
        values = re.findall(rf"^- {key}：([^\r\n]*)", body, re.M)
        if len(values) != 1 or not values[0].strip():
            raise HandoffError(f"{state} 缺少或重复字段：{key}")
        return values[0].strip().strip("`")

    if field("分支") != branch or field("状态") != "ACTIVE" or field("schema") != "rolling-continuity/v1":
        raise HandoffError(f"{state} 分支、状态或版本不符：{branch}")
    parts = re.split(r"^##[ \t]+([^\r\n]+)\r?$", body, flags=re.M)
    headings = parts[1::2]
    sections = dict(zip(headings, parts[2::2]))
    for heading in SECTIONS:
        if headings.count(heading) != 1 or not sections[heading].strip():
            raise HandoffError(f"{state} 章节缺失、重复或为空：{heading}")

    # Read blob bytes, not local files: line endings, binary assets and the index may differ.
    paths = re.findall(r"`([^`\r\n]+)`", sections["关键资产（按需读取）"])
    if not paths:
        raise HandoffError("关键资产缺少反引号标注的仓库路径")
    assets = []
    for path in dict.fromkeys(paths):
        if path == state or path not in files:
            raise HandoffError(f"关键资产缺失或自引用：{path}")
        blob = git(root, "rev-parse", f"{snapshot}:{path}").strip()
        data = git_bytes(root, "cat-file", "blob", blob)
        if not data.strip():
            raise HandoffError(f"空资产：{path}")
        assets.append({"path": path, "blob_sha": blob, "sha256": hashlib.sha256(data).hexdigest(),
                       "bytes": len(data)})
    return {
        "mode": "rolling_capsule", "branch": branch, "snapshot": snapshot,
        "state_file": state, "state_blob_sha": git(root, "rev-parse", f"{snapshot}:{state}").strip(),
        "status": "ACTIVE", "current_node": field("当前研究节点"),
        "next_action": sections["下一步唯一动作"].strip(), "assets": assets,
    }


def inspect(root=ROOT, ref="HEAD", *, staged=False):
    """Freeze the ref (or index tree) before resolving any dependencies."""
    snapshot = (git(root, "write-tree") if staged else
                git(root, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}")).strip()
    files = git(root, "ls-tree", "-rz", "--name-only", snapshot).split("\0")
    if TX_ACTIVE in files or TX_DIR + "README.md" in files:
        if TX_ACTIVE not in files:
            raise HandoffError("此 TX 快照没有滚动摘要；迁移前的快照请查当时的 TX 索引，不回退到 GZ。")
        if staged:
            if git(root, "diff", "--no-renames", "--diff-filter=A", "--name-only",
                   "HEAD", snapshot, "--", "凭证/三线交叉_TX*.md"):
                raise HandoffError("不再新增逐轮 TX 接续凭证，请原位更新 " + TX_ACTIVE)
            changed = git(root, "diff", "--no-renames", "--name-only", "-z", "HEAD", snapshot,
                          "--", TX_DIR, "实验/*三线交叉*").split("\0")
            if any(changed) and TX_ACTIVE not in changed:
                raise HandoffError("TX 材料有变动，未同步暂存滚动摘要")
        return inspect_rolling(root, snapshot, files, TX_ACTIVE, "codex/triangulation")
    if GZ_ACTIVE in files:
        return inspect_rolling(root, snapshot, files, GZ_ACTIVE, "chatgpt/astrology-lineage")

    # Pre-capsule GZ snapshots retain the original receipt requirements.
    states = {}
    for path in files:
        match = STATE.fullmatch(path)
        if match:
            states.setdefault(int(match[1][2:]), []).append(path)
    if not states:
        return None

    latest = max(int(match[1]) for path in files if (match := PREFIX.match(path)))
    completed = max(states)
    if latest > completed:
        raise HandoffError(
            f"GZ{latest} 已出现但状态增量未提交。最后有状态增量的是 GZ{completed}。"
        )
    if len(states[completed]) != 1:
        raise HandoffError(f"GZ{completed} 有多个状态增量。")
    status = states[completed][0]
    body = git(root, "show", f"{snapshot}:{status}")
    if not re.search(rf"^# GZ{completed}(?:\s|$)", body, re.M):
        raise HandoffError(f"状态增量的标题缺少正确轮次：{status}")
    receipts = [path for path in files if (match := NEXT.fullmatch(path))
                and int(match[1][2:]) == completed]
    if len(receipts) != 1:
        raise HandoffError(f"GZ{completed} 需要唯一接续凭证，实际为 {len(receipts)} 份。")
    receipt = receipts[0]
    basename = receipt.split("/", 1)[1]
    explicit = set(RECEIPT.findall(body))
    next_round = NEXT.fullmatch(receipt)[2]
    if int(next_round[2:]) != completed + 1 or (explicit and explicit != {basename}):
        raise HandoffError(f"状态增量和接续凭证不匹配：{receipt}")

    evidence = [path for path in files if path.startswith(f"原始证据/GZ{completed}_")
                and path.endswith(("_chatgpt.md", "_codex.md"))]
    memo = re.compile(rf"^备忘/增量备忘_\d{{8}}_GZ{completed}_.+_chatgpt\.md$")
    analysis = [path for path in files if path != status
                and (memo.fullmatch(path) or (path.startswith(f"研究整理/GZ{completed}_")
                     and path.endswith("_chatgpt.md")))]
    experiments = [path for path in files if path.startswith(f"实验/GZ{completed}_")]
    if not evidence or not analysis:
        raise HandoffError(f"GZ{completed} 缺原始证据或研究整理。")
    for path in [receipt, *evidence, *analysis, *experiments]:
        if not git(root, "show", f"{snapshot}:{path}").strip():
            raise HandoffError(f"空交付文件：{path}")

    warning = None
    if f"接续凭证/{basename}" in body:
        warning = "状态增量写作“接续凭证/”，已按同名文件定位到仓库的“凭证/”。"
    return {
        "snapshot": snapshot, "round": f"GZ{completed}", "next_round": next_round,
        "status": status, "receipt": receipt, "evidence": evidence,
        "analysis": analysis, "experiments": experiments, "warning": warning
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("ref", nargs="?", help="committed revision (default: HEAD)")
    source.add_argument("--staged", action="store_true", help="check the index tree before commit")
    args = parser.parse_args()
    try:
        result = inspect(ref=args.ref or "HEAD", staged=args.staged)
        if result is None:
            raise HandoffError("该 Git 快照没有滚动摘要或旧版 GZ 状态增量。")
    except HandoffError as exc:
        parser.exit(1, f"{exc}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
