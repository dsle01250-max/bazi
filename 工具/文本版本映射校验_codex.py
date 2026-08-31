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


def compare(old_dir: Path, new_dir: Path, pattern: str, count: int) -> list[str]:
    failures = []
    for unit in range(1, count + 1):
        name = pattern.format(unit=unit)
        old = normalize((old_dir / name).read_text(encoding="utf-8-sig"))
        new = normalize((new_dir / name).read_text(encoding="utf-8-sig"))
        if old != new:
            failures.append(name)
    return failures


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare numbered text units after heading normalization.")
    parser.add_argument("--old", type=Path, required=True)
    parser.add_argument("--new", type=Path, required=True)
    parser.add_argument("--pattern", required=True, help="Python format, e.g. p{unit:03d}.txt")
    parser.add_argument("--count", type=int, required=True)
    args = parser.parse_args()

    failures = compare(args.old, args.new, args.pattern, args.count)
    assert normalize("# 卷上\n\n卷上\n\n正文") == normalize("# 卷上\n\n正文")
    assert normalize("# 卷上\n\n正文") != normalize("# 卷上\n\n异文")
    print(f"{'PASS' if not failures else 'FAIL'} matched={args.count-len(failures)}/{args.count} differing={failures}")
    raise SystemExit(1 if failures else 0)


if __name__ == "__main__":
    main()
