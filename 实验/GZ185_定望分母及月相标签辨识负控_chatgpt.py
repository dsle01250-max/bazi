# GZ185 reproducer: run GZ183 archived equations with frozen labels, then new diagnostics.
# Equivalent core cells actually run in Python Swiss 2.10.03; this wrapper not independently run.
from pathlib import Path
import runpy
from fractions import Fraction as F
g=runpy.run_path(str(Path(__file__).with_name('GZ183_1531全年相位与分母交叉_chatgpt.py')))
np,math,models,labels,obs,truth,months,starts=[g[k] for k in ('np','math','models','labels','obs','truth','months','starts')]
s,l,v,m=map(F,['2.3390306','2.96839048','1.1823','56.8288195'])
for den in (v,v-F('.082')):
    c=F('.082')*(s+l)/den
    print('1605',float(c),float(m+c),float((c-F('.36810329'))*1440))
x,y=map(F,['79.4224305','29.7201821'])
print('cubic',float(x*(4870600-(27*x+22100)*x)/10**8),float(y*(11110000-(325*y+28100)*y)/10**8))
Y,L,T=map(F,['365.2425','29.530593','27.5546'])
mid=324*Y;r=(mid+F('20.205'))%L;a=(mid+F('13.0205'))%T
rel=F(7,2)*L-r;q=(a+rel)%T-T/2
print('1605 states',float(mid),float(r),float(rel),float(q),float(q*F('12.2')))
print('sunrise margin min',float(F('.2408')-F('.1969227'))*1440)
D1,D2=models['D1'],models['A']
lab1=np.array([labels(t,i)[1] for i,t in enumerate(D1[:48])])
lab2=np.array([labels(t,i)[1] for i,t in enumerate(D2[:48])])
print('different labels',[(months[i//4],i%4,obs[i],lab1[i],lab2[i]) for i in range(48) if lab1[i]!=lab2[i]])
for name in ['1111','1121','1212','1222','2222']:
    arr=np.array([(D1 if name[i%4]=='1' else D2)[i] for i in range(53)])
    labs=np.array([labels(t,i)[1] for i,t in enumerate(arr[:48])])
    err=(arr[:52]-truth[:52])*1440
    print(name,np.sum(labs==obs),np.sqrt(np.mean(err**2)),np.sqrt(np.mean(err.reshape(13,4)**2,axis=0)))
for name,arr in [('D1',D1),('D2',D2)]:
    dt=np.floor(arr+116.5/360+.5).astype(int)
    shifts=np.array([int(i%4!=0 and labels(t,i)[1]!=dt[i]-starts[i//4]+1) for i,t in enumerate(arr)])
    diff=np.diff(dt-shifts)-np.diff(dt)
    print(name,'shifted',sum(shifts),'altered intervals',np.count_nonzero(diff),np.unique(diff,return_counts=True))
for k in range(4):
    d=abs((D1-D2)[k:52:4])*1440
    print(k,len(d),np.sqrt(np.mean(d*d)),d.max(),np.sum(d>=14.4),np.sum(d>=2.4))
