# P387 | ChatGPT-Web | Python 3, Swiss Ephemeris 2.10.03, numpy
import itertools
import swisseph as s
import numpy as np
def pos(j,p): return s.calc_ut(j,p,s.FLG_MOSEPH|s.FLG_SPEED)[0]
def wrap(x): return (x+180)%360-180
def dist(x,r):
    a,b=r
    return 0 if a<=x<=b else min(abs(wrap(x-a)),abs(wrap(x-b)))
j=s.julday(930,10,3,16,s.JUL_CAL)-7/24
J=int(j+.5); Jr=int(s.julday(975,1,25,12,s.JUL_CAL))
assert (J,Jr,Jr-J)==(2061016,2077201,16185)
assert ((J+49)%60,(J+11)%28,J%7)==(5,3,6)
assert J-1962169+1==98848
print('days',J,Jr,Jr-J,J-1962169+1,98848-22073,s.revjul(J-22073,s.JUL_CAL),s.revjul(J-22073+1,s.JUL_CAL))
ps=[s.MOON,s.SUN,s.JUPITER,s.MARS,s.SATURN,s.VENUS,s.MERCURY,s.MEAN_NODE,s.MEAN_APOG]
ranges=[(157.21,174.10),(194.11,194.11),(320.03,320.03),(174.10,187.14),(263.44,287.34),(197.79,197.79),(174.10,187.14),(78.56,109.03),(289.29,289.29),(316.67,336.82),(130.63,139.64)]
v=[pos(j,p)[0] for p in ps]
dark=[v[7],(v[7]+180)%360,v[8],(v[8]+180)%360]
print('930 seven',[(x,dist(x,r)) for x,r in zip(v[:7],ranges[:7])])
scores=sorted((sum(dist(x,r) for x,r in zip(p,ranges[7:])),p) for p in itertools.permutations(dark))
assert len(scores)==24 and scores[0][1]==(dark[1],dark[0],dark[2],dark[3])
print('930 dark',dark,scores)
old=np.array([302.2434,245.1534,103.6325,153.3210,341.9818,306.9349,321.0381,1.2128,181.4389])
p2=[s.SUN,s.MOON,s.JUPITER,s.MARS,s.SATURN,s.VENUS,s.MERCURY,s.MEAN_NODE,s.MEAN_APOG]
j2=s.julday(1113,1,15,2,s.JUL_CAL)-9/24
for shift in [-2,-1,0,1,2]:
    a=np.array([pos(j2+shift,p)[0] for p in p2]); e=wrap(old-a)
    bound=abs(wrap((old[5]-old[3])-(a[5]-a[3])))/2
    print('1113',shift,e[3],e[5],np.mean(abs(e)),bound)
    assert bound>13
a,b=pos(j2,s.MEAN_NODE)[0],pos(j2,s.MEAN_APOG)[0]
d=[a,(a+180)%360,b,(b+180)%360]
scores2=sorted((sum(abs(wrap(o-x)) for o,x in zip(old[-2:],p)),p) for p in itertools.permutations(d,2))
print('1113 dark',d,scores2,'speed',pos(j2,s.MARS)[3],pos(j2,s.VENUS)[3])
