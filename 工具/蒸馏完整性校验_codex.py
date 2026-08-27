from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class BookSpec:
    name: str
    pattern: str
    distill: str


SPECS = (
    BookSpec("宿曜经", "p*.txt", "蒸馏_20260827_宿曜经_codex.md"),
    BookSpec("灵台经", "ch*.txt", "蒸馏_20260827_灵台经_codex.md"),
    BookSpec("星命总括", "ch*.txt", "蒸馏_20260827_星命总括_codex.md"),
    BookSpec("张果星宗", "ch*.txt", "蒸馏_20260827_张果星宗_codex.md"),
    BookSpec("星学大成", "vol*.txt", "蒸馏_20260827_星学大成_codex.md"),
)


def judge(source_files: list[str], text: str) -> tuple[bool, list[str]]:
    missing = [name for name in source_files if name not in text]
    required = ("输入", "运算", "输出", "诚实缺口")
    missing_fields = [field for field in required if field not in text]
    return not missing and not missing_fields, missing + [f"字段:{x}" for x in missing_fields]


def main() -> None:
    parser = argparse.ArgumentParser(description="Check that each source unit is represented in its functional distillation.")
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--distill-root", type=Path, required=True)
    args = parser.parse_args()

    failures = 0
    total_units = 0
    for spec in SPECS:
        source_dir = args.source_root / "书籍" / spec.name
        distill_path = args.distill_root / "书籍" / spec.name / spec.distill
        source_files = sorted(path.stem for path in source_dir.glob(spec.pattern))
        text = distill_path.read_text(encoding="utf-8-sig")
        passed, missing = judge(source_files, text)
        total_units += len(source_files)
        failures += int(not passed)
        print(f"{'PASS' if passed else 'FAIL'} {spec.name}: units={len(source_files)} missing={missing}")

        # Canary must traverse the same judge: remove one real unit reference.
        if source_files:
            negative = text.replace(source_files[-1], "REMOVED_UNIT")
            negative_passed, _ = judge(source_files, negative)
            assert not negative_passed, f"negative canary did not flip for {spec.name}"
        positive_passed, _ = judge(source_files, text)
        assert positive_passed == passed

    print(f"books={len(SPECS)} source_units={total_units} failures={failures}")
    raise SystemExit(1 if failures else 0)


if __name__ == "__main__":
    main()
