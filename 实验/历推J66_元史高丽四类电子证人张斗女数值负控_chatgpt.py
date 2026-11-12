#!/usr/bin/env python3
"""J66 digital variant sensitivity; E1 only, no original Yuan woodblock inspected."""
import json, math
from fractions import Fraction as F
N="角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split()
H="危 奎 胃 毕 井 柳 张 轸 氐 尾 斗 女".split()
L=list(map(F,"12.87 9.56 16.4 5.48 6.27 17.95 9.59 23.47 6.9 11.12 9.0075 15.95 18.32 9.34 17.87 12.36 15.81 11.08 16.5 .05 10.28 31.03 2.11 13 6.31 17.79 20.09 18.75".split()))
C=list(map(F,"12.6491 1.7363 3.7456 6.8805 8.3494 3.8680 15.2606 10.0797 1.1452 3.0115 2.7685 2.0638".split()))
S={};t=F(0)
for n,l in zip(N,L): S[n]=t;t+=l
assert t==F("365.2575")
def test(dou,nu,zhang):
 c=C[:];c[10]+=F(dou);c[11]+=F(nu);c[6]+=F(zhang)
 b=[S[n]+d for n,d in zip(H,c)]
 w=[(b[(i+1)%12]-b[i])%t for i in range(12)]
 assert sum(w,F(0))==t
 diffs=[w[i]-w[i+6] for i in range(6)]
 return math.sqrt(sum(float(v*v) for v in diffs)/6),[float(v) for v in diffs]
def main():
 cases={"Siku_Dou2_Nu2_Zhang26":(0,0,0),
        "Shidian_Dou2_Nu2_Zhang36":(0,0,"0.10"),
        "Wikisource_Dou3_Nu2_Zhang26":(1,0,0),
        "Koryo_Dou3_Nu1_Zhang26":(1,-1,0),
        "Dou3_Nu2_Zhang36_cross_negative_control":(1,0,"0.10")}
 expected=[.579866155534,.582387120679,.006690166914,.578398442541,.054541345173]
 out={}
 for (label,args),e in zip(cases.items(),expected):
  v,d=test(*args);assert abs(v-e)<1e-9
  out[label]={"rmse":round(v,12),"six_diffs":[round(x,4) for x in d]}
 print(json.dumps({"evidence":"E1 on E2 electronic transcriptions, NOT early-print E3","old_circle":str(t),"out":out,"limits":["Original printed vol54 page not visually collated","Recorded electronic text may contain OCR errors","Antipodal equality necessary not unique to equal RA model","No remote CI"]},ensure_ascii=False,indent=2))
if __name__=="__main__":main()
