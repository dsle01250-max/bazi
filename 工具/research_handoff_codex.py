#!/usr/bin/env python3
"""Validate the rolling ChatGPT continuity capsule in a committed Git snapshot.

The current branch uses one mutable ACTIVE_RESEARCH_STATE file. Historical
snapshots without that file fall back to the legacy GZ state/receipt validator.
"""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ACTIVE = "研究整理/ACTIVE_RESEARCH_STATE_chatgpt.md"
REQUIRED_HEADINGS = (
    "## 当前研究目标",
    "## 最近完成的实际操作",
    "## 已确认结果与证据等级",
    "## 未决问题与竞争解释",
    "## 已完成事项（禁止重复）",
    "## 下一步唯一动作",
    "## 关键资产（按需读取）",
)
PREFIX = re.compile(
    r"^(?:(?:研究整理|原始证据|凭证|实验)/|备忘/增量备忘_\d{8}_)"
    r"GZ(\d+)(?=[_转])"
)
STATE = re.compile(r"^研究整理/(GZ\d+)_状态(?:与)?日志增量_chatgpt\.md$")
NEXT = re.compile(r"^凭证/(GZ\d+)转(GZ\d+)_.+_chatgpt\.md$")
RECEIPT = re.compile(r"(?:接续凭证/|凭证/)(GZ\d+转GZ\d+_[^\s。；]+?_chatgpt\.md)")


class HandoffError(ValueError):
    pass


def git(root, *args):
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        encoding="utf-8",
    )
    if result.returncode:
        raise HandoffError(result.stderr.strip() or f"Git failed: {args[0]}")
    return result.stdout


def git_bytes(root, *args):
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
    )
    if result.returncode:
        raise HandoffError(result.stderr.decode("utf-8", "replace").strip()
                           or f"Git failed: {args[0]}")
    return result.stdout


def section(body, heading):
    pattern = r"(?ms)^" + re.escape(heading) + r"\s*\n(.*?)(?=^## |\Z)"
    match = re.search(pattern, body)
    return match.group(1).strip() if match else ""


def inspect_rolling(root, snapshot):
    body = git(root, "show", f"{snapshot}:{ACTIVE}")
    missing = [heading for heading in REQUIRED_HEADINGS if heading not in body]
    if missing:
        raise HandoffError("滚动接续摘要缺少必要章节：" + "；".join(missing))

    next_action = section(body, "## 下一步唯一动作")
    if not next_action:
        raise HandoffError("滚动接续摘要没有明确的下一步唯一动作。")

    asset_section = section(body, "## 关键资产（按需读取）")
    paths = []
    for line in asset_section.splitlines():
        for candidate in re.findall(r"\u0060([^\u0060]+)\u0060", line):
            if "/" in candidate and not candidate.startswith(("http://", "https://")):
                if candidate not in paths:
                    paths.append(candidate)

    if not paths:
        raise HandoffError("关键资产章节没有列出可核验的仓库路径。")

    assets = []
    for path in paths:
        blob = git(root, "rev-parse", f"{snapshot}:{path}").strip()
        data = git_bytes(root, "show", f"{snapshot}:{path}")
        assets.append({
            "path": path,
            "blob_sha": blob,
            "sha256": hashlib.sha256(data).hexdigest(),
            "bytes": len(data),
        })

    def metadata(label):
        match = re.search(r"^- " + re.escape(label) + r"：(.+)$", body, re.M)
        return match.group(1).strip() if match else None

    return {
        "mode": "rolling_capsule",
        "snapshot": snapshot,
        "state_file": ACTIVE,
        "state_blob_sha": git(root, "rev-parse", f"{snapshot}:{ACTIVE}").strip(),
        "status": metadata("状态"),
        "current_node": metadata("当前研究节点"),
        "next_action": next_action,
        "assets": assets,
    }


def inspect_legacy(root, snapshot):
    """Read old snapshots that predate the rolling active-state capsule."""
    files = git(root, "ls-tree", "-rz", "--name-only", snapshot, "--",
                "研究整理", "原始证据", "凭证", "备忘", "实验").split("\0")
    states = {}
    for path in files:
        match = STATE.fullmatch(path)
        if match:
            states.setdefault(int(match[1][2:]), []).append(path)
    if not states:
        return None

    numbered = [int(match[1]) for path in files if (match := PREFIX.match(path))]
    latest = max(numbered) if numbered else max(states)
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

    return {
        "mode": "legacy_gz_receipt",
        "snapshot": snapshot,
        "round": f"GZ{completed}",
        "next_round": next_round,
        "status": status,
        "receipt": receipt,
        "evidence": evidence,
        "analysis": analysis,
        "experiments": experiments,
    }


def inspect(root=ROOT, ref="HEAD"):
    snapshot = git(root, "rev-parse", "--verify", "--end-of-options",
                   ref + "^{commit}").strip()
    names = git(root, "ls-tree", "-r", "--name-only", "-z", snapshot).split("\0")
    if ACTIVE in names:
        return inspect_rolling(root, snapshot)
    return inspect_legacy(root, snapshot)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ref", nargs="?", default="HEAD")
    args = parser.parse_args()
    try:
        result = inspect(ref=args.ref)
        if result is None:
            raise HandoffError("该Git快照既没有滚动活动摘要，也没有旧版GZ接续记录。")
    except HandoffError as exc:
        parser.exit(1, f"{exc}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
