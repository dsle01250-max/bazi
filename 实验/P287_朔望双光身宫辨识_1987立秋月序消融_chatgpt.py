#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P287 E1: phase-dependent body-house identifiability; historical source NOT verified.
pyswisseph2.10.03 required for live astronomy; standard-library algebra always runs.
Not actual Yuan dynasty zodiac/palaces; 30 degree tropical bins λ=0->index0 are synthetic.
"""
import json
from collections import Counter

def m12(x): return x % 12

def body(s,l,h):
    m=m12(s+3-h)
    a=m12(l+9-h)
    b=m12(m+6)
    c=l
    assert m12(a-b)==m12(l-s)
    return [m,a,b,c]

def test_algebra():
    count=Counter()
    for s in range(12):
        for l in range(12):
            for h in range(12):
                m,a,b,c=body(s,l,h)
                assert (a==b)==(s==l)
                assert (a==c)==(h==9)
                count["n"]+=1
                count["A_eq_B"]+=int(a==b)
                count["A_eq_C"]+=int(a==c)
                count["all_three"]+=int(a==b==c)
    assert dict(count)=={"n":1728,"A_eq_B":144,"A_eq_C":144,"all_three":12}
    return dict(count)

def hour_branch(local_h):
    """Branch: zi=23:00-00:59, chou=01:00-02:59, ..."""
    return (local_h+1)//2%12

EVENTS=[
  ((1925,5,22,15,48),(23,48),[2,2,0,5,11,11,2],[61.011813,61.011433]),
  ((1987,8,9,0,30),(8,30),[4,10,4,3,3,9,10],[135.918678,310.098455]),
  ((1987,8,8,1,15),(9,15),[4,9,5,2,1,8,9],[134.990537,295.326959]),
  ((1987,8,8,1,45),(9,45),[4,9,5,2,1,8,9],[135.010495,295.644089]),
]
def test_ephemeris():
    import swisseph as swe  # no downloads; caller must have MOSEPH
    out=[]
    for utc,local,expected,expected_lon in EVENTS:
        y,mo,d,h,mi=utc
        jd=swe.julday(y,mo,d,h+mi/60)
        sun=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]%360
        moon=swe.calc_ut(jd,swe.MOON,swe.FLG_MOSEPH)[0][0]%360
        s=int(sun//30)
        l=int(moon//30)
        hh=hour_branch(local[0])
        check=[s,l,hh]+body(s,l,hh)
        assert check==expected,(utc,check,expected)
        assert abs(sun-expected_lon[0])<0.001
        assert abs(moon-expected_lon[1])<0.001
        out.append({"utc":utc,"local_east8":local,"sun_deg":round(sun,6),
          "moon_deg":round(moon,6),"relative_deg":round((moon-sun)%360,6),
          "sector_s":s,"sector_l":l,"hour_branch":hh,
          "ming":check[3],"A":check[4],"B":check[5],"C":check[6]})
    assert out[2]["sector_s"]==out[3]["sector_s"]
    assert out[2]["sector_l"]==out[3]["sector_l"]
    assert out[2]["hour_branch"]==out[3]["hour_branch"]
    assert out[2]["sun_deg"]<135<out[3]["sun_deg"]
    return out

if __name__=="__main__":
    counts=test_algebra()
    try:
        results=test_ephemeris()
        ephem="PASS_pyswisseph_MOSEPH"
    except ImportError:
        results=[]
        ephem="NOT_RUN_swe_missing"
    print(json.dumps({"algebra":"PASS","counts":counts,"ephemeris":ephem,
        "events":results,"S1_fine_cells":0,"E3_birth":0,"E4_full_chart":0},
        ensure_ascii=False,sort_keys=True,indent=2))
