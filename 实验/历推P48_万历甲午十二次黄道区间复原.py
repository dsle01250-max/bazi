#!/usr/bin/env python3
"""Reconstruct the Wanli-甲午 ecliptic widths of the Chinese 十二次.

Sources:
- 朱载堉《圣寿万年历》卷一, "黄道宿度" and "黄道十二次宿度".
- 朱载堉《历学新说五》, same Wanli 甲午 coordinate epoch.
- The source gives a full circle as 365.25 traditional du and explicitly says
  "赤道有常，黄道无定"; ecliptic boundary positions are to be updated by 岁差.

This is a transparent transcription and geometry audit, not a reconstruction
of the Song coordinate epoch. The Song 《五行精纪》 mansion-group labels are
included as a broad textual crosswalk, not as precise sector boundaries.
No modern 30-degree zodiac boundaries are used as inputs.
"""
import csv
import sys

FULL_CIRCLE_OLD = 365.25
MODERN_DEGREES_PER_OLD_DU = 360.0 / FULL_CIRCLE_OLD

LODGE_ORDER = [
    "角", "亢", "氐", "房", "心", "尾", "箕", "斗", "牛", "女", "虚", "危",
    "室", "壁", "奎", "娄", "胃", "昴", "毕", "觜", "参", "井", "鬼", "柳",
    "星", "张", "翼", "轸",
]

# 朱载堉《历学新说五》"黄道宿度" (decimal old-degree units).
# 1 old du = 100 fen; 1 fen = 100 miao.
LODGE_LENGTHS = {
    "角": 12.74, "亢": 9.45, "氐": 16.21, "房": 5.42, "心": 6.20,
    "尾": 17.81, "箕": 9.58, "斗": 23.63, "牛": 6.98, "女": 11.25,
    "虚": 9.10, "危": 16.13, "室": 18.44, "壁": 9.33, "奎": 17.74,
    "娄": 12.23, "胃": 15.63, "昴": 10.95, "毕": 16.35, "觜": 0.05,
    "参": 10.24, "井": 31.23, "鬼": 2.13, "柳": 13.15, "星": 6.38,
    "张": 18.00, "翼": 20.22, "轸": 18.68,
}

# 朱载堉《圣寿万年历》卷一 "黄道十二次宿度", in 次 order.
# Values are offsets within the named lodge, decimal old-degree units.
BOUNDARIES = [
    ("星纪", "斗", 3.7796),
    ("玄枵", "女", 2.0884),
    ("娵訾", "危", 12.8031),
    ("降娄", "奎", 1.7367),
    ("大梁", "胃", 3.7045),
    ("实沈", "毕", 6.8133),
    ("鹑首", "井", 8.3611),
    ("鹑火", "柳", 3.9167),
    ("鹑尾", "张", 15.4423),
    ("寿星", "轸", 10.0642),
    ("大火", "氐", 1.1339),
    ("析木", "尾", 2.9818),
]

# 《五行精纪》卷28 "十二宫分歌（书广录）" broad mapping.
# These are lodge labels attached to a sign/次; boundary cuts can split a lodge.
TEXTUAL_LODGE_GROUPS = {
    "星纪": ("斗", "牛"),
    "玄枵": ("女", "虚", "危"),
    "娵訾": ("室", "壁"),
    "降娄": ("奎", "娄"),
    "大梁": ("胃", "昴", "毕"),
    "实沈": ("觜", "参"),
    "鹑首": ("井", "鬼"),
    "鹑火": ("柳", "星", "张"),
    "鹑尾": ("翼", "轸"),
    "寿星": ("角", "亢"),
    "大火": ("氐", "房", "心"),
    "析木": ("尾", "箕"),
}

def reconstruct():
    cumulative = {}
    total = 0.0
    for lodge in LODGE_ORDER:
        cumulative[lodge] = total
        total += LODGE_LENGTHS[lodge]

    assert set(LODGE_LENGTHS) == set(LODGE_ORDER)
    assert abs(total - FULL_CIRCLE_OLD) < 1e-8, total
    assert len(BOUNDARIES) == 12
    assert len({x[0] for x in BOUNDARIES}) == 12

    starts = []
    for name, lodge, offset in BOUNDARIES:
        assert 0 <= offset < LODGE_LENGTHS[lodge], (name, lodge, offset)
        starts.append((name, lodge, offset, cumulative[lodge] + offset))

    rows = []
    for i, (name, start_lodge, start_offset, start_abs) in enumerate(starts):
        next_name, _next_lodge, _next_offset, next_abs = starts[(i + 1) % 12]
        width_old = (next_abs - start_abs) % FULL_CIRCLE_OLD
        width_modern = width_old * MODERN_DEGREES_PER_OLD_DU
        rows.append({
            "次": name,
            "起点宿": start_lodge,
            "起点宿内古度": start_offset,
            "终点次": next_name,
            "区间宽度古度": width_old,
            "区间宽度现代角度": width_modern,
            "相对等宫30度偏差": width_modern - 30.0,
            "五行精纪宿群标签_粗分非边界": "、".join(TEXTUAL_LODGE_GROUPS[name]),
        })

    assert abs(sum(x["区间宽度古度"] for x in rows) - FULL_CIRCLE_OLD) < 1e-8
    assert abs(sum(x["区间宽度现代角度"] for x in rows) - 360.0) < 1e-8

    # Textual crosswalk order is contiguous in the 28-lodge cycle.
    for group in TEXTUAL_LODGE_GROUPS.values():
        idx = [LODGE_ORDER.index(x) for x in group]
        assert idx == list(range(idx[0], idx[0] + len(idx))), group

    min_width = min(x["区间宽度现代角度"] for x in rows)
    max_width = max(x["区间宽度现代角度"] for x in rows)
    max_abs_dev = max(abs(x["相对等宫30度偏差"]) for x in rows)
    assert abs(min_width - 27.78263655) < 1e-6
    assert abs(max_width - 32.36983984) < 1e-6
    assert abs(max_abs_dev - 2.36983984) < 1e-6

    # 玄枵 starts at 女2.0884; the next 次 begins at 危12.8031.
    # The 玄枵 interval midpoint falls inside 虚宿 (not at its exact midpoint).
    xuan = next(x for x in rows if x["次"] == "玄枵")
    female_remainder = LODGE_LENGTHS["女"] - 2.0884
    midpoint_from_xuan_start = xuan["区间宽度古度"] / 2.0
    midpoint_into_xu = midpoint_from_xuan_start - female_remainder
    fraction_into_xu = midpoint_into_xu / LODGE_LENGTHS["虚"]
    assert 0 <= midpoint_into_xu <= LODGE_LENGTHS["虚"]
    assert abs(fraction_into_xu - 0.70008242) < 1e-6

    stats = {
        "周天古度": total,
        "平均每次古度": FULL_CIRCLE_OLD / 12.0,
        "现代最窄角度": min_width,
        "现代最宽角度": max_width,
        "最大偏离30度": max_abs_dev,
        "玄枵中点落入虚宿比例": fraction_into_xu,
        "总宽度现代角度": sum(x["区间宽度现代角度"] for x in rows),
    }
    return rows, stats

def write_csv(rows, stream):
    writer = csv.DictWriter(stream, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    for row in rows:
        writer.writerow({
            key: (f"{value:.6f}" if isinstance(value, float) else value)
            for key, value in row.items()
        })

if __name__ == "__main__":
    rows, stats = reconstruct()
    if len(sys.argv) > 1 and sys.argv[1] == "--csv":
        write_csv(rows, sys.stdout)
    else:
        for row in rows:
            print(
                row["次"],
                f'{row["区间宽度现代角度"]:.6f}°',
                f'偏差{row["相对等宫30度偏差"]:+.6f}°'
            )
        print("ALL_ASSERTIONS_PASS", stats)
