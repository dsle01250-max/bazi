#!/usr/bin/env python3
"""P50 mechanical audit of the 12-fold mapping tradition.

This script does NOT decide historical genealogy. It only verifies that the
normalized mapping in 五行精纪卷28 and the later 明代《重较司台历数命理琁璣》
is the same 12-entry (branch, Chinese 次, zodiac label, mansion group) table,
and that the mansion groups partition the 28 mansions exactly once.

Historical interpretation belongs in the P50 memo.
"""
import csv
import sys

MANSIONS = (
    "角","亢","氐","房","心","尾","箕","斗","牛","女","虚","危","室","壁",
    "奎","娄","胃","昴","毕","觜","参","井","鬼","柳","星","张","翼","轸"
)

FIVE_ELEMENTS = (
    ("辰","寿星","秤",("角","亢")),
    ("卯","大火","蝎",("氐","房","心")),
    ("寅","析木","人马",("尾","箕")),
    ("丑","星纪","磨羯",("斗","牛")),
    ("子","玄枵","瓶",("女","虚","危")),
    ("亥","娵訾","双鱼",("室","壁")),
    ("戌","降娄","白羊",("奎","娄")),
    ("酉","大梁","金牛",("胃","昴","毕")),
    ("申","实沈","阴阳",("觜","参")),
    ("未","鹑首","巨蟹",("井","鬼")),
    ("午","鹑火","狮子",("柳","星","张")),
    ("巳","鹑尾","双女",("翼","轸")),
)

# OCR-normalized from 《重较司台历数命理琁璣》"星宿野所之图".
MING_XUANJI = (
    ("辰","寿星","秤",("角","亢")),
    ("卯","大火","蝎",("氐","房","心")),
    ("寅","析木","人马",("尾","箕")),
    ("丑","星纪","磨羯",("斗","牛")),
    ("子","玄枵","瓶",("女","虚","危")),
    ("亥","娵訾","双鱼",("室","壁")),
    ("戌","降娄","白羊",("奎","娄")),
    ("酉","大梁","金牛",("胃","昴","毕")),
    ("申","实沈","阴阳",("觜","参")),
    ("未","鹑首","巨蟹",("井","鬼")),
    ("午","鹑火","狮子",("柳","星","张")),
    ("巳","鹑尾","双女",("翼","轸")),
)

def audit():
    assert len(FIVE_ELEMENTS) == len(MING_XUANJI) == 12
    exact = [a == b for a, b in zip(FIVE_ELEMENTS, MING_XUANJI)]
    assert all(exact)

    seen = []
    rows = []
    for i, (branch, ci, sign, group) in enumerate(FIVE_ELEMENTS):
        idx = [MANSIONS.index(x) for x in group]
        assert idx == list(range(idx[0], idx[0] + len(idx))), (branch, group)
        seen.extend(group)
        rows.append({
            "序": i + 1,
            "地支": branch,
            "十二次": ci,
            "宫名": sign,
            "宿群": "、".join(group),
            "五行精纪_vs_命理璇玑": "MATCH",
            "宿群连续": "YES",
        })

    assert tuple(seen) == MANSIONS, (seen, MANSIONS)
    assert len(set(seen)) == 28
    stats = {
        "mapping_matches": sum(exact),
        "mapping_total": len(exact),
        "mansion_count": len(seen),
        "unique_mansions": len(set(seen)),
        "partition_exact": tuple(seen) == MANSIONS,
    }
    return rows, stats

def write_csv(rows, out):
    w = csv.DictWriter(out, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

if __name__ == "__main__":
    rows, stats = audit()
    if len(sys.argv) > 1 and sys.argv[1] == "--csv":
        write_csv(rows, sys.stdout)
    else:
        for row in rows:
            print(row)
        print("ALL_ASSERTIONS_PASS", stats)
