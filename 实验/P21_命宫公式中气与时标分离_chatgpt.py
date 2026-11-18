#!/usr/bin/env python3
"""P21 命宫14/26、中气换月与时标分离；E1合成几何，不是历史出生盘语料。"""
import collections,datetime as dt,json,math,unittest
import swisseph as swe

B=("寅","卯","辰","巳","午","未","申","酉","戌","亥","子","丑")
P=("子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥")
SB=("戌","酉","申","未","午","巳","辰","卯","寅","丑","子","亥")
LATS=(0.,20.,40.,55.)
DATES=(("spring",(2027,3,22)),("summer",(2027,6,23)),("autumn",(2027,9,25)),("winter",(2027,12,24)))
LOCS=(("Greenwich",0.,0.),("Beijing",116.4074,8.),("Tokyo",139.6917,9.),
      ("Delhi",77.209,5.5),("NewYork",-74.006,-5.),("Moscow",37.6173,3.))
TERMS=("立春","雨水","惊蛰","春分","清明","谷雨","立夏","小满","芒种","夏至","小暑","大暑",
       "立秋","处暑","白露","秋分","寒露","霜降","立冬","小雪","大雪","冬至","小寒","大寒")
TARGETS=tuple((315+15*i)%360 for i in range(24))

def sun(j): return swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH)[0][0]%360
def diff(a,b): return (a-b+180)%360-180
def month(lon,mode="jie"):
    return int(((lon-(315 if mode=="jie" else 330))%360)//30)+1
def hb(hour): return B[(int(math.floor((hour+1)/2))+10)%12]
def hord(branch): return B.index(branch)+1
def mg(m,branch):
    s=m+hord(branch); n=14-s if s<14 else 26-s
    return B[n-1]
def mg_mod(m,branch): return B[(13-m-hord(branch))%12]
def mg_hand(m,branch):
    # 子=0...亥=11；月m落在(1-m)mod12；将出生时支标签叠于该位，
    # 顺数标签至卯，读取其所在固定支位。
    mp=(1-m)%12; hp=P.index(branch); qp=P.index("卯")
    return P[(mp+qp-hp)%12]
def jd(y,m,d,h=0.): return swe.julday(y,m,d,h)
def revh(j): return swe.revjul(j,swe.GREG_CAL)[3]
def cross(target):
    a=jd(2027,1,1); z=jd(2028,1,1); step=.5
    js=[a]; us=[sun(a)]; last=us[0]; x=a
    while x<z:
        x=min(x+step,z); cur=sun(x); us.append(us[-1]+diff(cur,last)); js.append(x); last=cur
    tu=target+360*math.ceil((us[0]-target)/360)
    while tu<=us[-1]+1e-9:
        for i in range(1,len(us)):
            if us[i-1]<=tu<=us[i]:
                lo,hi=js[i-1],js[i]; base=js[i-1]; bl=sun(base)
                for _ in range(60):
                    mid=(lo+hi)/2; u=us[i-1]+diff(sun(mid),bl)
                    if u<tu: lo=mid
                    else: hi=mid
                return (lo+hi)/2
        tu+=360
    raise ValueError(target)
def asc(j,lat,flags):
    return swe.houses_ex(j,lat,0.,hsys=b'P',flags=flags)[1][0]%360
def p19():
    swe.set_sid_mode(swe.SIDM_LAHIRI); rows=[]
    for lat in LATS:
      for _,d in DATES:
       for h in range(0,24,2):
        j=jd(*d,h); m=month(sun(j)); br=hb(h); g=mg(m,br)
        t=asc(j,lat,0); l=asc(j,lat,swe.FLG_SIDEREAL)
        rows.append((g,SB[int(t//30)],SB[int(l//30)]))
    return rows
def phase():
    swe.set_sid_mode(swe.SIDM_LAHIRI); out=[]
    for k in range(12):
      jie=(315+30*k)%360
      for off in (7.5,22.5):
       r=cross((jie+off)%360)
       for dh in range(-11,12,2):
        j=r+dh/24; m1=month(sun(j),"jie"); m2=month(sun(j),"qi"); br=hb(revh(j))
        g1,g2=mg(m1,br),mg(m2,br)
        for lat in LATS:
          t=SB[int(asc(j,lat,0)//30)]; l=SB[int(asc(j,lat,swe.FLG_SIDEREAL)//30)]
          out.append((off,g1,g2,t,l))
    return out
def local_h(j,lon,tz,basis):
    u=revh(j)
    if basis=="civil": return (u+tz)%24
    m=(u+lon/15)%24
    return m if basis=="lmt" else (m+swe.time_equ(j)*24)%24
def same_wall(j,lon,tz,basis):
    target=j+tz/24
    if basis=="civil": return j
    if basis=="lmt": return target-lon/15/24
    x=j
    for _ in range(12): x=target-lon/15/24-swe.time_equ(x)
    return x
def times():
    c={n:[0,0,0,0] for n,_,_ in LOCS}; w={n:[0,0,0,0] for n,_,_ in LOCS}
    j=jd(2027,1,1)+2.5/1440; z=jd(2028,1,1)
    while j<z:
      for n,lo,tz in LOCS:
        hs={x:local_h(j,lo,tz,x) for x in ("civil","lmt","lat")}
        bs={x:hb(hs[x]) for x in hs}; c[n][0]+=1
        c[n][1]+=bs["civil"]!=bs["lmt"]; c[n][2]+=bs["civil"]!=bs["lat"]; c[n][3]+=bs["lmt"]!=bs["lat"]
      j+=5/1440
    for target in TARGETS:
      r=cross(target)
      for dm in range(-120,121,5):
       base=r+dm/1440
       for n,lo,tz in LOCS:
        mv=[]
        for x in ("civil","lmt","lat"):
          mv.append(month(sun(same_wall(base,lo,tz,x))))
        w[n][0]+=1; w[n][1]+=mv[0]!=mv[1]; w[n][2]+=mv[0]!=mv[2]; w[n][3]+=mv[1]!=mv[2]
    return c,w
def pct(a,n): return round(100*a/n,3)
def summary():
    f=[(m,h,mg(m,h),mg_mod(m,h),mg_hand(m,h)) for m in range(1,13) for h in B]
    r=p19(); ph=phase(); tc,tw=times()
    p19s={"n":len(r),"lahiri_hits":sum(a==c for a,_,c in r),"tropical_hits":sum(a==b for a,b,_ in r)}
    ps={}
    for off in (7.5,22.5):
      q=[x for x in ph if x[0]==off]; n=len(q)
      ps[str(off)]={"n":n,
        "lahiri_jie_hits":sum(x[1]==x[4] for x in q),"lahiri_qi_hits":sum(x[2]==x[4] for x in q),
        "tropical_jie_hits":sum(x[1]==x[3] for x in q),"tropical_qi_hits":sum(x[2]==x[3] for x in q)}
      for k,v in list(ps[str(off)].items()):
        if k.endswith("_hits"): ps[str(off)][k.replace("_hits","_pct")]=pct(v,n)
    ts={n:{"n":v[0],"civil_vs_lmt":pct(v[1],v[0]),"civil_vs_lat":pct(v[2],v[0]),"lmt_vs_lat":pct(v[3],v[0])} for n,v in tc.items()}
    ws={n:{"n":v[0],"civil_vs_lmt_jie":pct(v[1],v[0]),"civil_vs_lat_jie":pct(v[2],v[0]),"lmt_vs_lat_jie":pct(v[3],v[0])} for n,v in tw.items()}
    return {"experiment":"P21","date":"2026-11-18","swisseph":"2.10.03","evidence_level":"E1",
      "formula_equivalence":{"n_pairs":144,"14_26_vs_mod12_mismatches":sum(a!=b for _,_,a,b,_ in f),
        "14_26_vs_hand_mismatches":sum(a!=c for _,_,a,_,c in f),
        "identity":"N ≡ 14-(m+h) mod 12; 26 is 14+12 normalization."},
      "p19_exact_grid":p19s,"phase_discrimination":ps,
      "time_basis_same_physical_instant":ts,"same_wall_clock_near_solar_terms":ws}
class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.s=summary()
    def test_formula(self):
        self.assertEqual(self.s["formula_equivalence"]["14_26_vs_mod12_mismatches"],0)
        self.assertEqual(self.s["formula_equivalence"]["14_26_vs_hand_mismatches"],0)
    def test_p19(self):
        self.assertEqual(self.s["p19_exact_grid"],{"n":192,"lahiri_hits":133,"tropical_hits":64})
    def test_phase(self):
        self.assertEqual(self.s["phase_discrimination"]["7.5"]["n"],576)
        self.assertEqual(self.s["phase_discrimination"]["22.5"]["n"],576)
        self.assertEqual(self.s["phase_discrimination"]["22.5"]["lahiri_jie_hits"],self.s["phase_discrimination"]["22.5"]["lahiri_qi_hits"])
    def test_time(self):
        self.assertTrue(all(v["n"]>100000 for v in self.s["time_basis_same_physical_instant"].values()))
    def test_wall(self):
        self.assertTrue(all(v["n"]==1176 for v in self.s["same_wall_clock_near_solar_terms"].values()))
if __name__=="__main__":
    s=summary(); print(json.dumps(s,ensure_ascii=False,indent=2)); unittest.main(argv=["p21"],exit=False)
