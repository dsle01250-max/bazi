# GZ495 Python calculations executed in chat; no modern solar input to predictions.
import swisseph as s
import numpy as np, math
U=72576000; S=73632888; B=897639909; L=970215909; T=962011956; P=8203953; Y=365.2425
base=52950849; off=116.4/360; flags=s.FLG_MOSEPH
wrap=lambda x:(x+180)%360-180
def phase(A,n): return 360*(A*n%U)/U
def W(label):
    A=base+label-1573
    w=phase(A,S)%60
    js=[s.julday(label-1,12,d,0,s.JUL_CAL) for d in range(1,32)]
    days=[j for j in js if (math.floor(j+.5)+49)%60==math.floor(w)]
    assert len(days)==1
    return days[0]-off+w%1,A
def evaluate(labels):
    records=[]
    for label in labels:
        w,A=W(label)
        for d in range(365):
            t=w+d
            D=(phase(A,B)+360*B/U/Y*d)%360
            M=(phase(A,T)+360*T/U/Y*d)%360
            lm=(270+phase(A,L)+360*L/U/Y*d)%360
            sun=(270+360/Y*d)%360
            tru=s.calc_ut(t,s.MOON,flags)[0][0]
            ts=s.calc_ut(t,s.SUN,flags)[0][0]
            ap=s.calc_ut(t,s.MEAN_APOG,flags)[0][0]
            G=6.289*math.sin(math.radians(M))
            E=1.274*math.sin(math.radians(2*D-M))
            V=.658*math.sin(math.radians(2*D))
            pred=[lm,lm+G,lm-G,lm+G+E+V,lm-G-E-V]
            records.append([label,d,*[wrap(p-tru) for p in pred],wrap(sun-ts),wrap(270+180+phase(A,P)+360*P/U/Y*d-ap),*[int((p%360)//30==tru//30) for p in pred]])
    return np.array(records)
for labels in [range(1564,1574),[1450],[1500],[1600],[1650]]:
    z=evaluate(labels)
    print(list(labels),len(z),'MAE',np.mean(abs(z[:,2:9]),axis=0),'RMS',np.sqrt(np.mean(z[:,2:9]**2,axis=0)),'MAX',np.max(abs(z[:,2:9]),axis=0),'bin',z[:,9:].sum(axis=0))
for label in [1564,1573]:
    t,A=W(label)
    print(label,s.revjul(t+off,s.JUL_CAL),[phase(A,n) for n in [L,T,P,2700,2710]],'apogee-relative minus M',wrap((270+phase(A,L))-(270+phase(A,P)+180)-phase(A,T)))
    print([(n,phase(A,n),(-phase(A,n)+270)%360) for n in [2700,2710,2710.4]])
print('years/degree',U/(360*2700),U/(360*2710),U/(360*2710.4))
# Actual chat run: N3650, MAE five lunar variants 4.0774138300,.8936792103,8.0546770205,.3159525030,8.1389387627.
# Mean solar MAE1.2344765146, mean apogee .5301884240 deg.
# Equal 30deg bin matches 3153/3551/2676/3615/2660.
# Four extra labels each365, G+E+V MAE .27692683/.23897270/.36282992/.37867451, matches360/362/361/361.
# 2710.4 floating diagnostic only, not accepted historical reading. Absolute tropical model with fixed winter anchor, NOT Yuan's historical true-longitude tables.
