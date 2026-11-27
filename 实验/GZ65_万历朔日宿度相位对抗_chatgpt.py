# GZ65: invariant separation test. Python 3, pyswisseph 2.10.03, Moshier.
import swisseph as s
names=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
m=[12.74,9.45,16.21,5.42,6.2,17.81,9.58,23.63,6.98,11.25,9.1,16.13,18.44,9.33,17.74,12.23,15.63,10.95,16.35,.05,10.24,31.23,2.13,13.15,6.38,18,20.22,18.68]
# Yuan transcription intentionally preserved: closure anomaly, not used in inference.
y=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.9,11.12,9.075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.5,.05,12.18,31.03,2.11,13,6.31,17.79,20.09,18.75]
# 1628 names 觜/参 are transposed in source: preserve printed labels, targets unaffected.
x=[10+35/60,10+40/60,17+54/60,4+46/60,7+33/60,15+36/60,9+20/60,23+51/60,7+41/60,11+39/60,9+59/60,20+7/60,15+41/60,13+16/60,11+29/60,13,13+1/60,8+29/60,13+58/60,11+33/60,1+21/60,30+25/60,5.5,16+6/60,8+23/60,18+4/60,17,13+3/60]
at=lambda a,k,d:sum(a[:names.index(k)])+d
wrap=lambda a:(a+180)%360-180
A=[at(m,k,d)*360/365.25 for k,d in [('角',7),('张',14),('危',13)]]
gap=(A[2]-A[0])%360
jd=s.julday(1578,1,18,0,s.GREG_CAL)
assert int(jd+.5)==int(s.julday(1578,1,8,0,s.JUL_CAL)+.5)==2297430
assert (int(jd+.5)+49)%60==19
assert abs(sum(m)-365.25)<1e-8
print(s.version, sum(m),sum(y),sum(x),A,gap)
origin=at(x,"室",11+40/60)
print("1628 proxy only",[(at(x,k,d*360/365.25)-origin-50*50.29/3600)%360 for k,d in [('角',7),('张',14),('危',13)]])
for h in [0,12,24]:
 t=jd+(h-116.4/15)/24
 N=s.calc_ut(t,s.MEAN_NODE,s.FLG_MOSEPH)[0][0]
 T=s.calc_ut(t,s.TRUE_NODE,s.FLG_MOSEPH)[0][0]
 B=s.calc_ut(t,s.MEAN_APOG,s.FLG_MOSEPH)[0][0]
 diffs=[(B-N)%360,(B-T)%360,(B-N-180)%360,(B-T-180)%360]
 print(h,N,T,B,diffs,min(abs(wrap(gap-d)) for d in diffs))
