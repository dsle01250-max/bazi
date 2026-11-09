#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推132L｜电子版宋史80、金史22、元史57：月纬函数与月食分的算子依赖审计。
E1: Fraction符号系数同一性、百分度单位变换、依赖图可达性和独立算子测试。
E2: 原文现行电子本；旧印原叶与历史实际执行UNKNOWN。
不从现代NASA食分拟合、不推宋→金→元的确定直接传播。
"""
from fractions import Fraction as F

# 角度采用“度/分/秒”=度、百分度、万分度；不得混进日法5230或7290。
CAL = {
    "宋纪元": {"Q":F(90)+F(94,100)+F(86,10000),
               "H":F(181)+F(89,100)+F(72,10000),
               "T":F(2400),"U":F(6800),"q":F(440),"D":F(7290),
               "moon_phase_ratio":F(324,4127)},
    "金大明": {"Q":F(90)+F(94,100)+F(84,10000),
               "H":F(181)+F(89,100)+F(68,10000),
               "T":F(1700),"U":F(5100),"q":F(340),"D":F(5230),
               "moon_phase_ratio":F(10,127)},
    "元庚午": {"Q":F(90)+F(94,100)+F(84,10000),
               "H":F(181)+F(89,100)+F(68,10000),
               "T":F(1700),"U":F(5100),"q":F(340),"D":F(5230),
               "moon_phase_ratio":F(10,127)},
}

# 宋《纪元历》“相乘，五百而一”/“滿一千三百七十五而一”
def song_two_stage(x,Q,H):
    x = min(x,H-x)  # 老少象分支，在0..交中度半周期内
    y = x - x*(Q-x)/500
    return y*(H-y)/1375

# 金/元“相减相乘，倍而退位为分，满百为度”“八因之，以百一十除为分，分满百为度”
# 单位：先×2后退一十位作为“分”，100分=1度；第二步×8/110分，100分=1度。
def jinyuan_two_stage(x,Q,H):
    x = min(x,H-x)
    first_correction_in_fen = 2*x*(Q-x)/10
    y = x - first_correction_in_fen/100
    latitude_in_fen = 8*y*(H-y)/110
    return latitude_in_fen/100

# 算术指纹: 2/(10*100)=1/500; 8/(110*100)=1/1375
assert F(2,10*100)==F(1,500)
assert F(8,110*100)==F(1,1375)
assert CAL["宋纪元"]["H"]==2*CAL["宋纪元"]["Q"]
assert CAL["金大明"]["H"]==2*CAL["金大明"]["Q"]
assert CAL["金大明"]["Q"]==CAL["元庚午"]["Q"]
assert CAL["金大明"]["H"]==CAL["元庚午"]["H"]

# DAG is a literal transcription of variables READ by the target chapter's algorithms,
# not a claim about every calculation in the entire historical astronomy tradition.
GRAPH = {
    "经望入交泛日":(),
    "太阳入气修正":(),
    "月转朓朒修正":(),
    "月转迟疾积度修正":(),
    "食既外限":(),
    "食外限":(),
    "食分定法":(),
    "纬支_定朔望加时入交":("经望入交泛日","太阳入气修正","月转朓朒修正"),
    "纬支_月行入交积度":("纬支_定朔望加时入交",),
    "纬支_月行入交定积度":("纬支_月行入交积度","月转迟疾积度修正"),
    "纬支_月入阴阳历积度":("纬支_月行入交定积度",),
    "月去黄道度":("纬支_月入阴阳历积度",),
    "食支_入交常日":("经望入交泛日","太阳入气修正"),
    "食支_入交定日":("食支_入交常日","月转朓朒修正"),
    "食支_交前后分":("食支_入交定日",),
    "月食分":("食支_交前后分","食既外限","食外限","食分定法"),
}
def ancestors(node):
    visited=set()
    def walk(x):
        for predecessor in GRAPH[x]:
            if predecessor not in visited:
                visited.add(predecessor);walk(predecessor)
    walk(node)
    return visited

assert "月去黄道度" not in ancestors("月食分")
assert "纬支_月入阴阳历积度" not in ancestors("月食分")
assert "经望入交泛日" in ancestors("月去黄道度")
assert "经望入交泛日" in ancestors("月食分")
assert "月转迟疾积度修正" in ancestors("月去黄道度")
assert "月转迟疾积度修正" not in ancestors("月食分")
assert "月转朓朒修正" in ancestors("月食分")

# 分度仍是朔望入交日换算，不是月纬角度。
def eclipse_magnitude_from_phase_distance(d,c):
    if d>c["U"]:
        return "N",None
    if d<=c["T"]:
        return "T",F(10)+(c["T"]-d)/c["q"]  # 既内分仅为条件性连续延拓
    return "P",(c["U"]-d)/c["q"]

for name,c in CAL.items():
    assert c["U"]-c["T"]==10*c["q"]
    assert c["U"]>c["T"]>0
    for i in range(0,81):
        x=c["H"]*F(i,80)
        assert song_two_stage(x,c["Q"],c["H"])==jinyuan_two_stage(x,c["Q"],c["H"])
    for frac in [F(0),F(1,4),F(1,2),F(3,4)]:
        d=c["T"]+(c["U"]-c["T"])*frac
        kind,mag=eclipse_magnitude_from_phase_distance(d,c)
        expected=F(10)*(1-frac)
        if frac>0:assert kind=="P"
        else: assert kind=="T"
        assert mag==expected
    assert eclipse_magnitude_from_phase_distance(c["U"]+1,c)[0]=="N"
    print(name,"Q",float(c["Q"]),"H",float(c["H"]),
          "latitude_at_45deg",float(song_two_stage(F(45),c["Q"],c["H"])),
          "magnitude_50percent_interval",float(eclipse_magnitude_from_phase_distance((c["T"]+c["U"])/2,c)[1]))

# Cross-calendar sample at SAME *angular input*, not same day or same lunar event.
s=CAL["宋纪元"]; j=CAL["金大明"]
for deg in [F(0),F(15),F(30),F(45),F(60),F(75),F(90)]:
    ss=song_two_stage(deg,s["Q"],s["H"])
    jj=jinyuan_two_stage(deg,j["Q"],j["H"])
    print("same_argument",float(deg),"latitude_Song",float(ss),"latitude_Jin",float(jj),
          "Delta_Jin_minus_Song",float(jj-ss))
assert abs(song_two_stage(F(45),s["Q"],s["H"])-jinyuan_two_stage(F(45),j["Q"],j["H"]))<F(1,50000)
print("DAG latitude ancestors",sorted(ancestors("月去黄道度")))
print("DAG eclipse ancestors",sorted(ancestors("月食分")))
print("PASS: exact ancient centesimal operator equivalence and parallel-output graph.")
print("LIMIT: textual schematic; no early folio verification, no claim of historical execution or transmission.")
