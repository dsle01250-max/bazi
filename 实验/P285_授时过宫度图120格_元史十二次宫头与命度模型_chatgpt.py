#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P285: 120/360 SECONDARY grid + 12 Yuan/Zhangguo/Xingxue cusp fingerprints.
S1 primary scan located at DJVU page45, but no individual character verified.
No interpolation for missing eight palaces. Pure Python stdlib.
"""
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def rd(path):
    with (ROOT/path).open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))
def main():
    cells=rd("原证/P285_授时过宫图360格覆盖_四宫二手120格余240未知_chatgpt.csv")
    assert len(cells)==360
    known=[x for x in cells if x["read_status"]=="SECONDARY_TRANSCRIPTION_NOT_S1_CELL_CHECKED"]
    assert len(known)==120
    assert {x["palace"] for x in known}=={"子","丑","巳","午"}
    assert len([x for x in cells if x["secondhand_mansion"]=="UNKNOWN"])==240
    assert all(x["independent_original_cell_check"]=="0" for x in cells)
    def loc(p,star,d):
        xs=[x for x in cells if x["palace"]==p and x["secondhand_mansion"]==star
            and x["secondhand_degree"]==str(d)]
        assert len(xs)==1
        return int(xs[0]["column_1_to_30"])
    assert loc("子","虛",6)==15
    assert loc("午","星",5)==16
    assert loc("子","女",3)==29
    assert loc("午","柳",4)==30
    assert loc("午","星",6)==15
    assert loc("午","柳",5)==29
    cusps=rd("原证/P285_元史十二次与张果星宗星学大成宫头整数指纹_chatgpt.csv")
    assert len(cusps)==12
    assert sum(int(x["Zhangguo_matches_floor"]) for x in cusps)==11
    assert sum(int(x["Xingxue_matches_floor"]) for x in cusps)==9
    assert {x["palace"] for x in cusps if x["Zhangguo_integer"]!=x["E2_Xingxue_Dacheng_integer"]}=={"子","丑","辰","巳"}
    widths=rd("原证/P285_120格元赤黄宿宽临界_坐标序数两释_chatgpt.csv")
    assert len(widths)==120
    assert sum(int(x["red_coord_exceeds"]) for x in widths)==2
    assert sum(int(x["yellow_coord_exceeds"]) for x in widths)==0
    assert sum(int(x["red_ordinal_exceeds"]) for x in widths)==0
    assert sum(int(x["yellow_ordinal_exceeds"]) for x in widths)==0
    offenders={(x["palace"],x["star"],int(x["reported_degree"])) for x in widths
               if x["red_coord_exceeds"]=="1"}
    assert offenders=={("子","虛",9),("巳","翼",19)}
    source=rd("原证/P285_古命度两例_同列次列与半周对照_chatgpt.csv")
    assert len(source)==2
    assert sum(int(x["same_column_hit"]) for x in source)==0
    assert sum(int(x["plus_one_column_hit"]) for x in source)==2
    assert sum(int(x["half_sky_floor_hit_from_P284"]) for x in source)==2
    print("P285 E1 PASS / 120 secondary / 240 UNKNOWN / no ancient cell S1_PASS")
    print("2 source life degrees: same column 0/2, next column 2/2, half-sky previous 2/2")
    print("12 cusp Zhangguo = Yuan floor 11/12; Xingxue 9/12")
    print("coordinate: RED outliers 2, YELLOW outliers 0; ordinal both 0")
    print("Cai Qi identity only provisional, born-988 from age conflicts 己丑989")
if __name__=="__main__":main()
