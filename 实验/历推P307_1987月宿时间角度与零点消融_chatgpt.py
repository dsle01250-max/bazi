# P307 E1: actual modern ephemeris experiment, not historical nativities.
# pyswisseph 2.10.03, numpy, scipy. Explicit built-in Moshier mode.
import swisseph as s
import numpy as np
from scipy.optimize import brentq
s.set_sid_mode(s.SIDM_LAHIRI)
F=s.FLG_MOSEPH|s.FLG_SIDEREAL|s.FLG_SPEED
L=360/27
W=[7,20,6,10,7,18,16,19,17]
YEAR=365.2425
def moon(t):
    x,flag=s.calc_ut(t,s.MOON,F)
    assert flag&s.FLG_MOSEPH
    return x[0],x[3]
def row(t,shift=0):
    lon,v=moon(t)
    lon=(lon+shift)%360
    i=int(lon/L)
    p=lon-i*L
    def delta(u):
        return ((moon(u)[0]+shift-lon+180)%360)-180
    a=brentq(lambda u:delta(u)+p,t-2,t,xtol=1e-9)
    b=brentq(lambda u:delta(u)-(L-p),t,t+2,xtol=1e-9)
    ft=(t-a)/(b-a)
    fa=p/L
    return i,v,a,b,ft,fa,W[i%9]*(fa-ft)*YEAR
def angle_balance(rows):
    return np.array([W[int(i)%9]*(1-p)*YEAR for i,p in zip(rows[:,0],rows[:,5])])
def main():
    start=s.julday(1987,1,1,12)
    rows=np.array([row(start+d) for d in range(365)])
    e=rows[:,-1]
    idx=int(np.argmax(abs(e)))
    print(s.version, 'n',len(e),'duration hours',min((rows[:,3]-rows[:,2])*24),max((rows[:,3]-rows[:,2])*24))
    print('abs mean median p90 max',np.mean(abs(e)),np.median(abs(e)),np.quantile(abs(e),.9),max(abs(e)), 'signed min/max',min(e),max(e))
    print('max',s.revjul(start+idx),rows[idx])
    for off in [1,-1]:
        rr=np.array([row(start+d,off) for d in range(365)])
        same=rr[:,0]==rows[:,0]
        diffs=angle_balance(rr)-angle_balance(rows)
        print(off,int(sum(~same)),np.median(abs(diffs[same])),max(abs(diffs[same])))
        assert np.allclose(abs(diffs[same]),np.array([W[int(i)%9]*YEAR/L for i in rows[same,0]]))
    print('1987-08-10',row(s.julday(1987,8,10,12)))
    assert len(e)==365 and all((rows[:,4]>=0)&(rows[:,4]<=1))
    assert sum(W)==120
    assert sum([6,15,8,17,10,19,12,21])==108
    assert sum([4,3]*4)==28
if __name__=='__main__':
    main()
