#!/usr/bin/env python3
"""P56. Standard library. Historical-calendar convention is NOT verified."""
from datetime import date,timedelta
import csv,sys
records=[
 ("1113_Japan_Kotyk2018",date(1113,1,15),165428),
 ("1129_Formal_Zonggui_Niu2015",date(1129,2,12),171300),
 ("1268_Japan_Niu2015",date(1268,8,6),222245)
]
offsets={"木星":-74,"火星":222,"土星":-264,"金星":376,
         "水星":81,"太阳":-1,"月亮":-2,"紫气":-1288,
         "月孛":1235,"罗喉":560}
def julian_jdn(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083
def test():
    baseline=date(660,2,11)
    for name,d,n in records:
        assert d-timedelta(days=n)==baseline,(name,d,n)
    assert records[2][2]-records[0][2]==56817
    assert (records[2][1]-records[0][1]).days==56817
    assert (date(1268,8,6)-date(1113,1,14)).days==56818
    assert date(1113,1,14)-timedelta(days=165428)==date(660,2,10)
    assert (1268-1984)%60==4 and (1269-1984)%60==5
    assert julian_jdn(1531,2,4)-0.5==2280289.5
    days=julian_jdn(1531,2,4)-julian_jdn(930,10,3)
    assert days==219274
    phase=(284.58-360*days/10228)%360
    assert abs(phase-126.684028157998)<0.000001
    assert len(offsets)==10 and offsets["紫气"]==-1288
    assert "计都" not in offsets # Generated from Rahu + half circuit
    return days,phase
if __name__=="__main__":
    days,phase=test()
    if "--csv" in sys.argv:
        w=csv.writer(sys.stdout)
        w.writerow(["label","modern_date_Gregorian_assumption","accumulated","conditional_epoch"])
        for n,d,i in records:w.writerow([n,d.isoformat(),i,(d-timedelta(days=i)).isoformat()])
    else:
        print("ALL_ASSERTIONS_PASS")
        print("conditional three-way epoch",date(660,2,11))
        print("one-day 1113 date conflict remains")
        print("ZiQi days",days,"longitude",round(phase,8))
        print("offsets",offsets)
        print("NO CLAIM: historical rainy-season epoch, original JD or full planetary ephemeris")
