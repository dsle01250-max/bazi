"""Resolve the committed ChatGPT-Web GZ handoff without using rolling root logs."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREFIX = re.compile(r"^(?:(?:研究整理|原始证据|凭证|实验)/|备忘/增量备忘_\d{8}_)"
                    r"GZ(\d+)(?=[_转])")
STATE = re.compile(r"^研究整理/(GZ\d+)_状态(?:与)?日志增量_chatgpt\.md$")
NEXT = re.compile(r"^凭证/(GZ\d+)转(GZ\d+)_.+_chatgpt\.md$")
RECEIPT = re.compile(r"(?:接续凭证/|凭证/)(GZ\d+转GZ\d+_[^\s。；]+?_chatgpt\.md)")


class HandoffError(ValueError):
    pass


def git(root, *args):
    result = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8"
    )
    if result.returncode:
        raise HandoffError(result.stderr.strip() or f"Git failed: {args[0]}")
    return result.stdout


def inspect(root=ROOT, ref="HEAD"):
    """Return the newest complete GZ handoff or report a newer incomplete batch."""
    snapshot = git(root, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}").strip()
    files = git(root, "ls-tree", "-rz", "--name-only", snapshot, "--",
                "研究整理", "原始证据", "凭证", "备忘", "实验").split("\0")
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
    parser.add_argument("ref", nargs="?", default="HEAD")
    args = parser.parse_args()
    try:
        result = inspect(ref=args.ref)
        if result is None:
            raise HandoffError("该 Git 快照尚未使用 GZ 状态增量。")
    except HandoffError as exc:
        parser.exit(1, f"{exc}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
