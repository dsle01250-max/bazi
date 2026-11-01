#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《大衍历》整数宿度内部闭合检查：运行表氐15 vs 报告层氐16。
Python 3 stdlib; no ephemeris; no assumption about which manuscript is original.
"""
SECTORS = {
    "北": {"斗":26,"牛":8,"女":12,"虚":10,"危":17,"室":16,"壁":9},
    "西": {"奎":16,"娄":12,"胃":14,"昴":11,"毕":17,"觜":1,"参":10},
    "南": {"井":33,"鬼":3,"柳":15,"星":7,"张":18,"翼":18,"轸":17},
    "东": {"角":12,"亢":9,"氐":15,"房":5,"心":5,"尾":18,"箕":11},
}
def main():
    assert sum(map(len, SECTORS.values())) == 28
    totals = {direction:sum(stars.values()) for direction,stars in SECTORS.items()}
    assert totals == {"北":98,"西":81,"南":111,"东":75}, totals
    assert sum(totals.values()) == 365
    mixed = {direction:dict(stars) for direction,stars in SECTORS.items()}
    mixed["东"]["氐"] = 16
    after = {direction:sum(stars.values()) for direction,stars in mixed.items()}
    assert after["东"] == 76 and sum(after.values()) == 366
    print("Historical operating table integer sums:",totals, "grand:",365)
    print("Incompatible splice: swap only Di15 to Di16:",after, "grand:",366)
    print("PASS: source-layer splice violates the operating table's own closure")
    print("The original table includes additional 虚分; no precise annual length inferred")
if __name__ == "__main__":
    main()
