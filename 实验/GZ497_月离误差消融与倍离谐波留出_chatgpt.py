# GZ497 actual Python run. 15-degree sparse source from GZ496; R15 provisional image correction.
import swisseph as s, numpy as np, math
U=72576000; S=73632888; B=897639909; L=970215909; T=962011956; Y=365.2425
base=52950849; off=116.4/360; flags=s.FLG_MOSEPH
wrap=lambda x:(x+180)%360-180
def phase(A,n): return 360*(A*n%U)/U
def W(label):
    A=base+label-1573
    w=phase(A,S)%60
    ds=[s.julday(label-1,12,d,0,s.JUL_CAL) for d in range(1,32) if (math.floor(s.julday(label-1,12,d,0,s.JUL_CAL)+.5)+49)%60==math.floor(w)]
    assert len(ds)==1
    return ds[0]-off+w%1,A
xs=np.arange(0,181,15)
F=np.array([0,128,255,379,498,604,690,742,745,676,524,288,0])/60
G=np.array([0,70,135,193,241,273,289,284,260,217,155,81,0])/60
R=np.array([0,0,63,91,116,135,147,150,142,121,90,47,0])/60
Rfix=R.copy();Rfix[1]=30/60
ww=np.array([0,1,3,8,13,20,27,35,43,49,55,59,60])
def f(v,arr,signed=True):
    v=v%360
    return np.interp(min(v,360-v),xs,arr)*(-1 if signed and v>180 else 1)
def eval_labels(labels):
    a=[]
    for label in labels:
        w,A=W(label)
        for d in range(365):
            t=w+d; D=(phase(A,B)+360*B/U/Y*d)%360; M=(phase(A,T)+360*T/U/Y*d)%360
            lm=(270+phase(A,L)+360*L/U/Y*d)%360
            tru=s.calc_ut(t,s.MOON,flags)[0][0]
            X=(2*D)%360; m=(M+180+f(X,F))%360
            z=min(X,360-X); q=f(X,ww,False); qi=math.floor(q+.5)
            k=math.floor(z+.5)
            qn=math.floor(np.interp(k,xs,ww)+.5)
            known=[3,4,4,4,4,5,5,5,5,6,6,6,7,7,7]
            qp=known[k-30] if 30<=k<=44 else qn
            p0=lm-f(m,G)-q/60*f(m,R)
            p1=lm-f(m,G)-q/60*f(m,Rfix)
            p2=lm-f(m,G)-qi/60*f(m,Rfix)
            p3=lm-f(m,G)-qn/60*f(m,Rfix)
            p4=lm-f(m,G)-qp/60*f(m,Rfix)
            V=.658*np.sin(np.radians(X))
            a.append([label,d,X,M,tru,*[wrap(p-tru) for p in [p0,p1,p2,p3,p4,p4+V,p4-V]],*[wrap(p-p0) for p in [p1,p2,p3,p4]]])
    return np.array(a)
def design(a):
    x=np.radians(a[:,2]); m=np.radians(a[:,3])
    return np.column_stack([np.ones(len(a)),np.sin(x),np.cos(x),np.sin(m),np.cos(m),np.sin(x-m),np.cos(x-m)])
a=eval_labels(range(1564,1574)); b=eval_labels([1450,1500,1600,1650])
coeff=np.linalg.lstsq(design(a),-a[:,9],rcond=None)[0]
for z in [a,b]:
    residual=z[:,9]; X=design(z)
    print(len(z),'MAE',np.mean(abs(z[:,5:12]),axis=0),'RMS',np.sqrt(np.mean(z[:,5:12]**2,axis=0)))
    print('max changes',np.max(abs(z[:,12:]),axis=0),'mean changes',np.mean(abs(z[:,12:]),axis=0))
    print('local coefficients',np.linalg.lstsq(X,-residual,rcond=None)[0])
    print('signed mean',residual.mean(),'V only fit',np.dot(X[:,1],-residual)/np.dot(X[:,1],X[:,1]),'frozen train regression MAE',np.mean(abs(residual+X@coeff)), 'fixed V MAE',np.mean(abs(z[:,10])))
    print('increment direct rounding',np.mean(abs(z[:,13]-z[:,12])),np.max(abs(z[:,13]-z[:,12])),'nearest',np.mean(abs(z[:,14]-z[:,13])),np.max(abs(z[:,14]-z[:,13])),'patch',np.mean(abs(z[:,15]-z[:,14])),np.max(abs(z[:,15]-z[:,14])))
print('frozen coefficients',coeff)
# Actual output N3650 MAE [.54715438,.54359368,.54348973,.54347869,.54359174,.40530514,.88432048]
# N1460 [.53887083,.53517620,.53493312,.53505410,.53517939,.39815010,.87604525]
# fitted coefficients [ .28951288,.65677479,.00484287,.39314733,.09143084,.05696550,-.01041943]
# local holdout [.27649859,.65087952,.00799018,.39467821,.08463798,.05236139,-.01201986]
# frozen 7-parameter residual regression MAE .22632061884 / .23111743909 (training / extra eras)
# This fitted diagnostic is NOT historical calendar formula nor independent preregistered blind test.
