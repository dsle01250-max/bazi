#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J78 preregistration, not a falsified "autopsy" of 877 woodblock S.P.6.

Data sources:
- Wang Xiaohu 2016: S.P.6/Or.8210 P.6, 784..877, annual table
- S.612 978-year palace cycle (J76/J77; mathematically extrapolated)
- Sui Xiao Ji 五行大义 5-word generator (J77)
No historical observed cell values are inserted.
"""
import json
from math import lcm
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
ASSIGNED_TARGET={"子":"庚","午":"庚","丑":"辛","未":"辛","寅":"戊","申":"戊",
 "卯":"己","酉":"己","辰":"丙","戌":"丙","巳":"丁","亥":"丁"}
WORDS={1:"土",3:"火",5:"水",7:"金",9:"木"}
OBSERVED_877={
 # Copy only text verified from an original print or a located, attributable facsimile.
 # 804: {"male":5,"female":7,"nayin":"水","source_page":"..."},
}
YEARS=(784,804,805,844,864,865,877,904,924,964,978)
def wrap(n):return (n-1)%9+1
def gz(y):
 i=(y-1984)%60
 return STEMS[i%10]+BRANCHES[i%12]
def h180(y):return wrap(980-y),wrap(y-977)
def h60(y):return h180(784+(y-784)%60)
def sui_nayin(y):
 g=gz(y); words=(STEMS.index(ASSIGNED_TARGET[g[1]])-STEMS.index(g[0]))%10+1
 return WORDS[words]
def classify(observed):
 if not observed:return "OPEN: historical 877 cells not yet transcribed"
 pairs=[(804,864),(805,865)]
 judgments=[]
 for y1,y2 in pairs:
  if y1 not in observed or y2 not in observed:continue
  a=(observed[y1]["male"],observed[y1]["female"])
  b=(observed[y2]["male"],observed[y2]["female"])
  judgments.append({"years":[y1,y2],"same":a==b,
    "difference_mod9":[(b[0]-a[0])%9,(b[1]-a[1])%9]})
 return judgments or "OPEN: no complete same-ganzhi pair of original observations"
def main():
 assert lcm(60,9)==180
 assert h180(784)==h180(964)==(7,5)
 assert h180(804)==(5,7) and h180(864)==(8,4)
 assert h180(805)==(4,8) and h180(865)==(7,5)
 assert h60(804)==h60(864)==(5,7)
 assert h60(805)==h60(865)==(4,8)
 for y1,y2 in ((804,864),(805,865)):
  assert gz(y1)==gz(y2)
  assert sui_nayin(y1)==sui_nayin(y2)=="水"
  a,b=h180(y1),h180(y2)
  assert ((b[0]-a[0])%9,(b[1]-a[1])%9)==(3,6)
 assert all(h180(y)==h180(y+180) for y in range(784,1100))
 assert all(h180(y)!=h180(y+60) for y in range(784,1100))
 for k,v in OBSERVED_877.items():
  assert 784<=k<=877 and {"male","female","nayin","source_page"}<=set(v)
  assert 1<=v["male"]<=9 and 1<=v["female"]<=9
 results=[{"year":y,"ganzhi":gz(y),"sui_nayin_prediction":sui_nayin(y),
           "H180_palace_prediction":list(h180(y)),
           "H60_palace_prediction":list(h60(y)),
           "historical_observation":OBSERVED_877.get(y)} for y in YEARS]
 print(json.dumps({
  "E1_arithmetic":"PASS (local fixed-phase preregistration)",
  "E3_original_four_cells":"OPEN: zero of four observed",
  "joint_ganzhi_palace_cycle":180,
  "test":"H180 predicts palace (+3,-3) modulo 9 after 60 years; H60 predicts identity",
  "historical_classification":classify(OBSERVED_877),
  "rows":results,
  "limits":["784/964 phase is mathematical extrapolation, not 877 actual data",
            "877 year-table range established, individual 804/805/864/865 ink remains unverified",
            "Four years come from one woodblock object, not four independent specimens",
            "A/B modern transcriptions of 六十甲子纳音行性法 lack pressmarks; not E3"],
 },ensure_ascii=False,indent=2))
if __name__=="__main__":main()
