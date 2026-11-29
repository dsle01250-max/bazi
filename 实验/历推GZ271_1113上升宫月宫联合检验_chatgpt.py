import swisseph as s
from scipy.optimize import brentq
from collections import Counter
s.set_sid_mode(s.SIDM_LAHIRI)
def angles(d,h):
    jd=s.julday(1113,1,d,h-9,s.JUL_CAL)
    a=s.houses_ex(jd,35.0116,135.7681,b'W')[1][0]
    b=s.houses_ex(jd,35.0116,135.7681,b'W',s.FLG_SIDEREAL)[1][0]
    m=s.calc_ut(jd,s.MOON,s.FLG_MOSEPH)[0][0]
    n=s.calc_ut(jd,s.MOON,s.FLG_MOSEPH|s.FLG_SIDEREAL)[0][0]
    return a,b,m,n
for d in (14,15):
    for h in (1,2,3): print(d,h,angles(d,h))
    root=brentq(lambda h:angles(d,h)[0]-240,1,3)
    ct=Counter()
    for i in range(120):
        a,b,m,n=angles(d,1+i/60)
        for label,v in [('trop_asc',a//30==7),('trop_moon',m//30==8),('trop_joint',a//30==7 and m//30==8),('sid_asc',b//30==7),('sid_moon',n//30==8),('sid_joint',b//30==7 and n//30==8)]: ct[label]+=int(v)
    print(d,root,dict(ct))
