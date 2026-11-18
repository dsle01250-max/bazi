#!/usr/bin/env python3
"""P49 audit: Tongtian 赤道/黄道过宫.

Primary text:
宋史卷84: 周天分=4,383,090, 策法=12,000; 赤道过宫 eleven
printed rows + missing 巳 row; 黄道过宫 twelve rows; conversion rule:
yellow_local = red_local * yellow_full_lodge / red_full_lodge.

Textual correction:
钱大昕《廿二史考异》卷68引李锐:
- Tongtian 周天度 should be 365.2575 (the printed residual mixes Chengtian).
- 赤道过宫缺巳行; derived value 张15.0908.

Cross-epoch control only:
宋史卷79 崇宁纪元历 (1106) red/yellow lodge lengths. They are NOT
silently treated as 1199 observations. A minimal derived Tongtian working
red-lodge candidate changes only 虚 by +0.0003 so that the lodge circuit
sums to the corrected Tongtian 365.2575 and the printed grid can be audited.
"""
from math import sqrt
import csv
import sys

ORDER = [
    "斗","牛","女","虚","危","室","壁","奎","娄","胃","昴","毕","觜","参",
    "井","鬼","柳","星","张","翼","轸","角","亢","氐","房","心","尾","箕"
]
RED_1106 = {
    "斗":25.0,"牛":7.25,"女":11.25,"虚":9.2572,"危":15.5,"室":17.0,"壁":8.75,
    "奎":16.5,"娄":12.0,"胃":15.0,"昴":11.25,"毕":17.25,"觜":0.5,"参":10.5,
    "井":33.25,"鬼":2.5,"柳":13.75,"星":6.75,"张":17.25,"翼":18.75,"轸":17.0,
    "角":12.0,"亢":9.25,"氐":16.0,"房":5.75,"心":6.25,"尾":19.25,"箕":10.5,
}
YELLOW_1106 = {
    "斗":23.0,"牛":7.0,"女":11.0,"虚":9.2572,"危":16.0,"室":18.0,"壁":9.5,
    "奎":18.0,"娄":12.75,"胃":15.5,"昴":11.0,"毕":16.5,"觜":0.5,"参":9.75,
    "井":30.5,"鬼":2.5,"柳":13.25,"星":6.75,"张":17.75,"翼":20.0,"轸":18.5,
    "角":12.75,"亢":9.75,"氐":16.25,"房":5.75,"心":6.0,"尾":18.25,"箕":9.5,
}

TONGTIAN_ZHOUTIAN_FEN = 4_383_090
TONGTIAN_CEFA = 12_000
TONGTIAN_CIRCLE = TONGTIAN_ZHOUTIAN_FEN / TONGTIAN_CEFA
LICHE_EXACT = TONGTIAN_CIRCLE / 24
SECTOR_EXACT = TONGTIAN_CIRCLE / 12
LICHE_DISPLAY = 15.2191
SECTOR_DISPLAY = 2 * LICHE_DISPLAY

BRANCHES = ["亥","戌","酉","申","未","午","巳","辰","卯","寅","丑","子"]
SECTOR_NAME = {
    "亥":"娵訾","戌":"降娄","酉":"大梁","申":"实沈","未":"鹑首","午":"鹑火",
    "巳":"鹑尾","辰":"寿星","卯":"大火","寅":"析木","丑":"星纪","子":"玄枵",
}
RED_SOURCE = {
    "亥":("危",12.9616,"宋史卷84现存"),
    "戌":("奎",2.1498,"宋史卷84现存"),
    "酉":("胃",4.0880,"宋史卷84现存"),
    "申":("毕",8.2762,"宋史卷84现存"),
    "未":("井",10.4644,"宋史卷84现存"),
    "午":("柳",5.1526,"宋史卷84现存"),
    "巳":("张",15.0908,"李锐补算/廿二史考异"),
    "辰":("轸",9.5290,"宋史卷84现存"),
    "卯":("氐",1.7172,"宋史卷84现存"),
    "寅":("尾",4.1554,"宋史卷84现存"),
    "丑":("斗",4.8436,"宋史卷84现存"),
    "子":("女",3.0318,"宋史卷84现存"),
}
YELLOW_SOURCE = {
    "亥":("危",13.4717),"戌":("奎",1.3725),"酉":("胃",4.1915),
    "申":("毕",7.8204),"未":("井",9.4289),"午":("柳",5.0027),
    "巳":("张",15.6244),"辰":("轸",9.6500),"卯":("氐",1.7451),
    "寅":("尾",3.8664),"丑":("斗",4.3592),"子":("女",2.9507),
}

def cumulative(lengths):
    out, total = {}, 0.0
    for lodge in ORDER:
        out[lodge] = total
        total += lengths[lodge]
    return out, total

def shortest_cycle_delta(a, b, circle):
    return (a - b + circle/2) % circle - circle/2

def reconstruct():
    assert abs(sum(RED_1106.values()) - 365.2572) < 1e-10
    assert abs(sum(YELLOW_1106.values()) - 365.2572) < 1e-10
    assert abs(TONGTIAN_CIRCLE - 365.2575) < 1e-12
    assert abs(LICHE_EXACT - 15.2190625) < 1e-12
    assert abs(SECTOR_EXACT - 30.438125) < 1e-12

    # Minimal derived working candidate: not a quoted 1199 28-lodge table.
    red_candidate = dict(RED_1106)
    red_candidate["虚"] += TONGTIAN_CIRCLE - sum(red_candidate.values())
    assert abs(red_candidate["虚"] - 9.2575) < 1e-10
    cum, total = cumulative(red_candidate)
    assert abs(total - TONGTIAN_CIRCLE) < 1e-10

    # 子正玄枵之中 = 虚宿7度.
    center_zi = cum["虚"] + 7.0
    rows = []
    for k, branch in enumerate(BRANCHES):
        lodge, red_local, red_status = RED_SOURCE[branch]
        red_abs = (cum[lodge] + red_local) % total
        # First boundary is one displayed 历策 from 子正 center;
        # each next boundary adds two displayed 历策.
        expected_abs = (center_zi + (1 + 2*k) * LICHE_DISPLAY) % total
        grid_residual = shortest_cycle_delta(red_abs, expected_abs, total)
        assert abs(grid_residual) < 1e-9, (branch, red_abs, expected_abs)

        yellow_lodge, yellow_local = YELLOW_SOURCE[branch]
        assert yellow_lodge == lodge
        # Explicitly a CROSS-EPOCH negative control using 1106 full-lodge ratios.
        yellow_from_1106 = (
            red_local * YELLOW_1106[lodge] / RED_1106[lodge]
        )
        cross_epoch_residual = yellow_local - yellow_from_1106
        rows.append({
            "支": branch,
            "次": SECTOR_NAME[branch],
            "赤道宿": lodge,
            "赤道宿内度": red_local,
            "赤道来源": red_status,
            "候选工作赤道绝对度_斗0": red_abs,
            "显示历策网格绝对度_斗0": expected_abs,
            "赤道网格残差": grid_residual,
            "黄道宿": yellow_lodge,
            "卷84黄道宿内度": yellow_local,
            "误用1106黄赤宿比所得黄道度": yellow_from_1106,
            "跨历元黄道残差": cross_epoch_residual,
        })

    # Li Rui correction is independently reproduced.
    si = next(r for r in rows if r["支"] == "巳")
    assert si["赤道宿"] == "张"
    assert abs(si["赤道宿内度"] - 15.0908) < 1e-10

    cross = [r["跨历元黄道残差"] for r in rows]
    stats = {
        "统天周天古度": TONGTIAN_CIRCLE,
        "理论历策": LICHE_EXACT,
        "理论每宫": SECTOR_EXACT,
        "显示历策": LICHE_DISPLAY,
        "显示每宫": SECTOR_DISPLAY,
        "显示每宫累加12次闭合超额": 12*SECTOR_DISPLAY - TONGTIAN_CIRCLE,
        "1106赤道周天": sum(RED_1106.values()),
        "候选虚宿全度": red_candidate["虚"],
        "赤道网格最大绝对残差": max(abs(r["赤道网格残差"]) for r in rows),
        "跨历元黄道平均绝对残差": sum(abs(x) for x in cross)/len(cross),
        "跨历元黄道RMS": sqrt(sum(x*x for x in cross)/len(cross)),
        "跨历元黄道最大绝对残差": max(abs(x) for x in cross),
    }
    assert abs(stats["显示每宫累加12次闭合超额"] - 0.0009) < 1e-10
    assert abs(stats["跨历元黄道最大绝对残差"] - 0.9727363636363635) < 1e-10
    return rows, stats

def write_csv(rows, stream):
    writer = csv.DictWriter(stream, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    for row in rows:
        writer.writerow({
            k: (f"{v:.9f}" if isinstance(v, float) else v)
            for k, v in row.items()
        })

if __name__ == "__main__":
    rows, stats = reconstruct()
    if len(sys.argv) > 1 and sys.argv[1] == "--csv":
        write_csv(rows, sys.stdout)
    else:
        for row in rows:
            print(row["支"], row["次"], row["赤道宿"], f'{row["赤道宿内度"]:.4f}',
                  row["赤道来源"], f'grid_resid={row["赤道网格残差"]:+.9f}',
                  f'cross_epoch_yellow_resid={row["跨历元黄道残差"]:+.6f}')
        print("ALL_ASSERTIONS_PASS")
        for k, v in stats.items():
            print(k, v)
