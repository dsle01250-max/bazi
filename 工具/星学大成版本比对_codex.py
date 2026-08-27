from __future__ import annotations

import argparse
import re
from pathlib import Path


def normalize(text: str) -> str:
    lines = text.replace("\r\n", "\n").splitlines()
    while lines and not lines[0].strip():
        lines.pop(0)
    title = ""
    if lines and lines[0].startswith("# "):
        title = lines.pop(0)[2:].strip()
    while lines and not lines[0].strip():
        lines.pop(0)
    if lines and lines[0].strip() == title:
        lines.pop(0)
    return re.sub(r"\s+", "", "\n".join(lines))


def judge(old_dir: Path, new_dir: Path) -> tuple[bool, list[str]]:
    failures: list[str] = []
    for unit in range(1, 30):
        name = f"vol{unit:03d}.txt"
        old = normalize((old_dir / name).read_text(encoding="utf-8-sig"))
        new = normalize((new_dir / name).read_text(encoding="utf-8-sig"))
        if old != new:
            failures.append(name)
    return not failures, failures


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare two 29-unit 星学大成 text editions.")
    parser.add_argument("--old", type=Path, required=True)
    parser.add_argument("--new", type=Path, required=True)
    args = parser.parse_args()

    passed, failures = judge(args.old, args.new)
    positive, _ = judge(args.old, args.new)
    assert positive == passed
    fake = normalize("# 第一卷\n\n第一卷\n\n正文")
    assert fake == normalize("# 第一卷\n\n正文"), "heading normalization canary failed"
    assert fake != normalize("# 第一卷\n\n异文"), "negative text canary failed"
    print(f"{'PASS' if passed else 'FAIL'} matched={29-len(failures)}/29 differing={failures}")
    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main()
