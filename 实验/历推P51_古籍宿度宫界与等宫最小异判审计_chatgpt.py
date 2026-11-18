#!/usr/bin/env python3
# P51 ChatGPT-Web: historical palace boundary models, no external dependencies.
# Values taken from frozen P48 1594 CSV; does NOT reconstruct actual birth dates.
from pathlib import Path
import csv
import statistics
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "数据" / "历推P48_万历甲午十二次黄道宽度.csv"
ZHANG = {
    "星纪": ("丑","斗",4), "玄枵": ("子","女",2),
    "娵訾": ("亥","危",12), "降娄": ("戌","奎",1),
    "大梁": ("酉","胃",3), "实沈": ("申","毕",6),
    "鹑首": ("未","井",8), "鹑火": ("午","柳",3),
    "鹑尾": ("巳","张",15), "寿星": ("辰","轸",10),
    "大火": ("卯","氐",1), "析木": ("寅","尾",3)
}
XING = dict(ZHANG)
for name, degree in [("星纪",3),("玄枵",1),("鹑尾",14),("寿星",9)]:
    branch, lodge, _ = XING[name]
    XING[name] = (branch, lodge, degree)

def reconstruct():
    with SOURCE.open(encoding="utf-8-sig", newline="") as fh:
        ancient = list(csv.DictReader(fh))
    assert len(ancient) == 12
    expected = list(ZHANG)
    assert [row["次"] for row in ancient] == expected
    widths = [float(row["区间宽度现代角度"]) for row in ancient]
    assert abs(sum(widths) - 360.0) < 0.00001
    boundaries = []
    position = 0.0
    for width in widths:
        boundaries.append(position)
        position += width
    offsets = [value - 30*i for i,value in enumerate(boundaries)]
    # Under fixed cyclic order and small boundary displacements, angular
    # disagreement is sum |B_i - (30*i+phase)|. Its L1 optimum is the median.
    phase = statistics.median(offsets)
    displacements = [value - phase for value in offsets]
    assert max(map(abs,displacements)) < min(widths)/2
    total = sum(map(abs,displacements))
    assert abs(total - 18.084469) < 0.00002, total
    assert abs(total/360 - 0.0502346361) < 0.000001
    out = []
    for i,row in enumerate(ancient):
        name = row["次"]
        branch,lodge,zhang=ZHANG[name]
        branch2,lodge2,xing=XING[name]
        assert branch == branch2 and lodge == lodge2 == row["起点宿"]
        local = float(row["起点宿内古度"])
        out.append({
            "次":name,"宫支":branch,"古宿":lodge,
            "张果歌宿内古度":zhang,"星学歌宿内古度":xing,
            "1594宿内古度":f"{local:.4f}",
            "张果对1594差古度":f"{zhang-local:+.4f}",
            "星学对1594差古度":f"{xing-local:+.4f}",
            "1594黄道界相对角度":f"{boundaries[i]:.6f}",
            "最优相位等宫界相对角度":f"{(30*i+phase):.6f}",
            "边界差角度":f"{displacements[i]:+.6f}"
        })
    assert sum(zhang!=XING[name][2] for name,(_,_,zhang) in ZHANG.items()) == 4
    assert max(abs(float(row["张果对1594差古度"])) for row in out) < 0.917
    assert max(abs(float(row["星学对1594差古度"])) for row in out) < 1.443
    # Relative-angle holdout, NOT a historical Julian/Gregorian date.
    # 星纪 starts at 0; 玄枵 begins at 28.503129; equal-30 system
    # optimally begins at phase+30 = 30.744690.
    witness = 29.5
    assert boundaries[1] <= witness < boundaries[2]
    assert phase < witness < 30 + phase
    return out,phase,total

if __name__ == "__main__":
    rows,phase,total=reconstruct()
    if "--csv" in sys.argv:
        writer=csv.DictWriter(sys.stdout, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    else:
        print("ALL_ASSERTIONS_PASS")
        print("phase_deg",f"{phase:.6f}")
        print("min_angular_disagreement_deg",f"{total:.6f}")
        print("uniform_angle_fraction",f"{total/360:.8%}")
        print("relative_angle_29.5: H_E=玄枵(子), H_Z=星纪(丑)")
        print("CAUTION: 1594 frozen epoch, no absolute date, no Song holdout.")
