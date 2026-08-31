from __future__ import annotations

import argparse
import csv
from pathlib import Path


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def count_any(text: str, terms: tuple[str, ...]) -> int:
    return sum(text.count(term) for term in terms)


def classify(name: str, text: str) -> tuple[str, str, int]:
    substantive = {
        "三车一览卷一.txt": ("volume_1", "five-element/stem-branch/nayin rules->calendar-derived generators", 1),
        "三车一览卷二.txt": ("volume_2", "year-master/day-base four pillars->taishui/root/fortune evaluation", 2),
        "三车一览卷八.txt": ("volume_8", "shensha and wealth/gender rules->life-domain outputs", 8),
    }
    if name in substantive:
        category, route, volume = substantive[name]
        return category, route, volume
    if name == "三车一览内容及目录.txt":
        return "modern_contents_with_preface", "modern page metadata+transmitted preface->claimed 69-chapter design", 0
    if name == "三车一览目录.txt":
        return "navigation_shell", "page navigation without catalogue body", 0
    if "style=\"margin:auto" in text:
        return "broken_web_capture", "CSS/image placeholder without recoverable body", 0
    return "navigation_shell", "page navigation without recoverable body", 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit all captured San Che Yi Lan text files.")
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    files = sorted(args.source_dir.glob("*.txt"))
    assert len(files) == 15, f"expected 15 files, got {len(files)}"
    rows: list[dict[str, object]] = []
    texts: dict[str, str] = {}
    for path in files:
        text = decode(path)
        texts[path.name] = text
        category, route, volume = classify(path.name, text)
        rows.append(
            {
                "file": path.name,
                "chars": len(text),
                "category": category,
                "functional_route": route,
                "volume": volume,
                "recoverable_body": int(category.startswith("volume_")),
                "web_noise_terms": count_any(text, ("下载APP", "词频统计", "下一篇", "问题反馈", "style=\"")),
                "stem_branch_terms": count_any(text, ("十干", "十二支", "甲子", "干元", "支元")),
                "four_pillar_terms": count_any(text, ("四柱", "年为主", "日为本", "月为", "时为", "胎元")),
                "astronomy_terms": count_any(text, ("日月星辰", "七曜", "五星", "黄道", "宿")),
                "shensha_terms": count_any(text, ("天罗", "地网", "贵人", "禄马", "亡神", "劫杀", "羊刃")),
            }
        )

    recovered = sorted(int(row["volume"]) for row in rows if int(row["recoverable_body"]))
    assert recovered == [1, 2, 8], recovered
    assert "编成六十九章" in texts["三车一览内容及目录.txt"]
    assert "论十干十二支所出" in texts["三车一览卷一.txt"]
    assert "夫命以年为主" in texts["三车一览卷二.txt"] and "日为本" in texts["三车一览卷二.txt"]
    assert "论天罗地网" in texts["三车一览卷八.txt"] and "先将年作主" in texts["三车一览卷八.txt"]
    assert classify("三车一览卷五.txt", texts["三车一览卷五.txt"])[0] == "broken_web_capture"
    assert classify("三车一览卷三.txt", texts["三车一览卷三.txt"])[0] == "navigation_shell"
    assert classify("三车一览卷一.txt", texts["三车一览卷一.txt"])[0] != "navigation_shell"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    shells = sum(row["category"] == "navigation_shell" for row in rows)
    broken = sum(row["category"] == "broken_web_capture" for row in rows)
    print(f"PASS files=15 recovered_volumes=1,2,8 navigation_shells={shells} broken_web={broken}")


if __name__ == "__main__":
    main()
