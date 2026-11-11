#!/usr/bin/env python3
"""J31 fixed-phase replication: P.4071 (930) vs Khara-Khoto (1171/1047).
Python stdlib only. Dates are JULIAN, not proleptic Gregorian.
Historical evidence and non-independence controls: see J31 evidence ledger.
"""
from math import lcm
LODGES=tuple("角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split())
OBS={7:"参",8:"井",9:"鬼",10:"星",11:"张",12:"轸"}
DATES={
 1171:{7:(1171,8,4),8:(1171,9,2),9:(1171,10,1),10:(1171,10,31),11:(1171,11,29),12:(1171,12,29)},
 1047:{7:(1047,7,26),8:(1047,8,24),9:(1047,9,22),10:(1047,10,22),11:(1047,11,20),12:(1047,12,20)}
}
def julian_jdn(y,m,d):
 a=(14-m)//12
 yy=y+4800-a
 mm=m+12*a-3
 return d+(153*mm+2)//5+365*yy+yy//4-32083
def gregorian_jdn(y,m,d):
 a=(14-m)//12
 yy=y+4800-a
 mm=m+12*a-3
 return d+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045
def predict(jdn,base,phase=0):
 return LODGES[(LODGES.index("房")+jdn-base+phase)%28]
def test():
 base=julian_jdn(930,10,3)
 assert base==2061016 and base%7==6   # Sunday
 assert (base+49)%60==5                # 己巳
 assert lcm(60,28,7)==420
 assert gregorian_jdn(2000,1,1)==2451545
 assert (2451545+49)%60==54           # 戊午
 out={}
 for y,months in DATES.items():
  out[y]={m:predict(julian_jdn(*dt),base) for m,dt in months.items()}
 assert out[1171]==OBS
 assert sum(out[1047][m]==OBS[m] for m in OBS)==0
 diffs=[julian_jdn(*DATES[1171][m])-julian_jdn(*DATES[1047][m]) for m in OBS]
 assert diffs==[45300]*6
 assert (45300%60,45300%28,45300%7)==(0,24,3)
 scores=[sum(predict(julian_jdn(*DATES[1171][m]),base,k)==OBS[m] for m in OBS) for k in range(28)]
 assert scores.count(6)==1 and scores.count(0)==27
 # Optional modern sanity check is NOT an independent historical witness.
 assert predict(gregorian_jdn(2026,11,15),base)=="房"
 assert gregorian_jdn(2026,11,15)%7==6
 for m in OBS:
  assert (julian_jdn(*DATES[1171][m])+49)%60 == (julian_jdn(*DATES[1047][m])+49)%60
 print("PASS J31 930 Julian Oct3 JDN",base,"Sunday 己巳 房日兔")
 print("month obs 1171 1047 JDN1171 JDN1047")
 for m in OBS:
  print(m,OBS[m],out[1171][m],out[1047][m],julian_jdn(*DATES[1171][m]),julian_jdn(*DATES[1047][m]))
 print("PASS 1171 6/6; 1047 0/6; 28 phases: exactly 1 all match")
 print("PASS Δ45300 mod 60=0 (纳音无区分), mod28=24, mod7=3; joint lcm=420")
 print("LIMIT: six month starts from ONE correlated manuscript; 28宿+60干支 is not independent of weekday+干支")
if __name__=="__main__":
 test()
