#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P294 conditional mansion chart segmentation from Xingxue Dacheng j.1+j.2.
E2 modern Siku transcription / E1 computational reconstruction; NOT S1.
'三五居东壁'=15, '一增双是鬼'=3, '虚星无十度'=9 are CONDITIONAL readings.
Do not present approximate verse widths as attested physical 365.25-degree sky.
"""
import json
from fractions import Fraction as Q

HOSTS="斗 牛 女 虛 危 室 壁 奎 婁 胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫 角 亢 氐 房 心 尾 箕".split()
BASE=list(map(Q,[24,7,"11.5",9,16,18,15,"17.5",13,"14.5",11,16,"0.5",9,30,3,14,7,19,19,"18.5",13,9,16,5,5,17,10]))
# (sign, previous-to-current cusp in j.1, left-stem marker, right-stem marker in j.2)
ROWS=[
 ("子",("女",1),("壬","危",6),("癸","女",8)),
 ("丑",("斗",3),("癸","牛",2),("艮","斗",10)),
 ("寅",("尾",3),("艮","箕",6),("甲","尾",9)),
 ("卯",("氐",1),("甲","心",0),("乙","氐",7)),
 ("辰",("軫",9),("乙","亢",3),("巽","軫",16)),
 ("巳",("張",14),("巽","軫",1),("丙","翼",4)),
 ("午",("柳",3),("丙","張",1),("丁","柳",11)),
 ("未",("井",8),("丁","鬼",1),("坤","井",15)),
 ("申",("畢",6),("坤","井",2),("庚","畢",13)),
 ("酉",("胃",3),("庚","畢",0),("辛","胃",11)),
 ("戌",("奎",1),("辛","婁",7),("乾","奎",9)),
 ("亥",("危",12),("乾","壁",2),("壬","室",4)),
]
ROUGH=list(map(Q,["31.5","27.75","28.5","29.5","30.75",30,30,"27.5",28,"27.5",32,"32.5"]))
def reconstruct(wall=Q(15),ghost=Q(3),void=Q(9)):
    w=dict(zip(HOSTS,BASE))
    w.update({"壁":Q(wall),"鬼":Q(ghost),"虛":Q(void)})
    x={}; C=Q(0)
    for h in HOSTS: x[h]=C; C+=w[h]
    def p(host,deg):
        assert Q(0)<=Q(deg)<=w[host],(host,deg,w[host])
        return x[host]+Q(deg)
    def r(a,b):return (a-b)%C
    result=[]
    for i,(sign,cusp,left,right) in enumerate(ROWS):
        old=ROWS[(i-1)%12][1]
        width=r(p(*old),p(*cusp))
        a=r(p(*old),p(*left[1:]))
        b=r(p(*left[1:]),p(*right[1:]))
        d=r(p(*right[1:]),p(*cusp))
        assert width==a+b+d and min(a,b,d)>0
        result.append(dict(sign=sign,width=width,left_stem=left[0],
                     left=a,branch_core=b,right_stem=right[0],right=d,
                     proxy_delta=width-ROUGH[i]))
    assert sum(t["width"] for t in result)==C
    for i,t in enumerate(result):
        assert t["left_stem"]==result[(i-1)%12]["right_stem"]
    return C,result
def serial(o):
    if isinstance(o,Q):return str(o)
    if isinstance(o,dict):return {k:serial(v) for k,v in o.items()}
    if isinstance(o,list):return [serial(v) for v in o]
    return o
def audit():
    C,rows=reconstruct()
    assert C==Q("367.5") and sum(ROUGH)==Q("355.5")
    assert "".join(t["sign"] for t in rows)=="子丑寅卯辰巳午未申酉戌亥"
    assert rows[0]["width"]==Q("31.5")
    assert [rows[0][k] for k in ("left","branch_core","right")]==[6,Q("18.5"),7]
    assert [r["sign"] for r in rows if r["proxy_delta"]==0]==["子"]
    assert max(abs(r["proxy_delta"]) for r in rows)==Q("5.5")
    stem_arcs=[]
    for i,row in enumerate(rows):
        stem_arcs.append({"stem":row["left_stem"],
             "from":rows[(i-1)%12]["sign"],"to":row["sign"],
             "old_degree":str(rows[(i-1)%12]["right"]+row["left"])})
    sensitivity={}
    for label,kwargs in [("wall9.5",{"wall":Q("9.5")}),
                         ("ghost2",{"ghost":Q(2)}),
                         ("void9.5",{"void":Q("9.5")})]:
        t,rr=reconstruct(**kwargs)
        sensitivity[label]={"total":str(t),"changed_signs":[r["sign"]
               for i,r in enumerate(rr) if r["width"]!=rows[i]["width"]]}
    assert sensitivity["wall9.5"]["changed_signs"]==["亥"]
    assert sensitivity["ghost2"]["changed_signs"]==["未"]
    assert sensitivity["void9.5"]["changed_signs"]==["子"]
    return serial({"status":"E1_CONDITIONAL_PASS","E2_S1":"Siku electronic E2, ancient print S1 0",
      "orientation":"reverse 28 mansion order","host_sum":C,"juan2_rough_sum":sum(ROUGH),
      "rows":rows,"cross_cusp_stem_arcs":stem_arcs,"sensitivity":sensitivity,
      "E3_birth":0,"E4_full_chart":0,"E5_transmission":"OPEN"})
if __name__=="__main__":
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
