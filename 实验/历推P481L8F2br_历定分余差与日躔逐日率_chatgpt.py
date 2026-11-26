# F2br, exact Fraction diagnostic; frozen F2bq/F2bl inputs. No historical rounding rule claimed.
from pathlib import Path
import runpy
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("历推P481L8F2bq_民日进退与晨昏双锚_chatgpt.py"))).items() if not k.startswith("__")})
E=[60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60]
H=[F(K[i+1]-K[i],DAY) for i in range(24)]
R=[F(e,84)/h for e,h in zip(E,H)]
slope=[2*(R[(i+1)%24]-R[i])/(H[i]+H[(i+1)%24]) for i in range(24)]
for i in [5,11,17,23]:slope[i]=slope[i-1]
v0=[R[i]-slope[i]*H[i]/2 for i in range(24)]
assert all(v0[i]*H[i]+slope[i]*H[i]**2/2==F(E[i],84) for i in range(24))
assert all(v0[i]==v0[i-1]+slope[i-1]*H[i-1] for i in [5,11,17,23])
def sun2(t,quad=False):
    n,p=divmod(t,Ytick);i=min(23,bisect_right(K,p)-1);x=F(p-K[i],DAY)
    return Z*(n+F(i,24))+Z*x/(24*H[i])+(slope[i]*x*(x-H[i])/2 if quad else 0)
def rnd(x):return (1 if x>=0 else -1)*((abs(x)+F(1,2))//1)
def dist(k,n,mode):
    if mode=='balanced':return [rnd(F(k*j,n))-rnd(F(k*(j-1),n)) for j in range(1,n+1)]
    q=int(F(k,n));rem=k-q*n
    return [q+(1 if rem>0 else -1)*int(j<abs(rem) if mode=='front' else j>=n-abs(rem)) for j in range(n)]
def test(w):
    lo=(N+71*w)*Ytick//Ptick;hi=(N+71*(w+1))*Ytick//Ptick
    ts=[phase_time(n) for n in range(4*lo,4*hi+1)]
    out=[];solarshift=[];bounds=[];days=[]
    for i,(t,u) in enumerate(zip(ts,ts[1:])):
        a,f=divmod(t,DAY);b,g=divmod(u,DAY);n=b-a
        raw=rawint(F(t,DAY),F(u,DAY));target=(sun2(u)-sun2(t)+Z/4)*84
        delta=target-raw;c=delta/n;k=rnd(delta);q=int(c);rr=rnd(c)
        ds=[dist(k,n,m) for m in ['front','back','balanced']]
        assert all(sum(d)==k for d in ds)
        errs=[max(abs(sum(d[:j])-c*j) for j in range(n+1)) for d in ds]
        cross=max(abs(sum(ds[0][:j])-sum(ds[1][:j])) for j in range(n+1))
        d1,d2=[label(ev(v),5) for v in [4*lo+i,4*lo+i+1]]
        l1,l2=leak(d1),leak(d2);g1,g2=(1-l1,1-l2) if i%4<2 else (l1,l2)
        dc=d2-d1;dur=dc+g2-g1;days.append(dc)
        out.append([n,abs(c),abs(delta-q*n),abs(delta-rr*n),abs(delta-k),*errs,cross,min(arate(a+j)+ds[2][j] for j in range(n)),abs(delta-rnd(delta/dc)*dc),abs(delta*(1-dur/dc)),abs(delta/dur-delta/dc)])
        solarshift.append(abs(sun2(t,True)-sun2(t)));bounds.append(abs((sun2(u,True)-sun2(t,True)-sun2(u)+sun2(t))*84))
    return dict(count=len(out),baseline=float(st.mean(x[1] for x in out)),n_min=min(x[0] for x in out),n_max=max(x[0] for x in out),
        trunc_max=float(max(x[2] for x in out)),trunc_mean=float(st.mean(x[2] for x in out)),uniform_round_max=float(max(x[3] for x in out)),uniform_round_mean=float(st.mean(x[3] for x in out)),distributed_max=float(max(x[4] for x in out)),distributed_mean=float(st.mean(x[4] for x in out)),
        front_max=float(max(x[5] for x in out)),back_max=float(max(x[6] for x in out)),balanced_max=float(max(x[7] for x in out)),front_back_max=float(max(x[8] for x in out)),min_rate=min(x[9] for x in out),civil_uniform_max=float(max(x[10] for x in out)),civil_duration_mismatch_max=float(max(x[11] for x in out)),civil_rate_diff_max=float(max(x[12] for x in out)),civil_days=[min(days),max(days)],solar_mean=float(st.mean(solarshift)),solar_max=float(max(solarshift)),solar_quarter_delta_max=float(max(bounds)))
def solar_grid():
    rows=[]
    for shift in [F(0),F(1,4),F(1,2),F(3,4)]:
        row=[]
        for i,h in enumerate(H):
            start=F(K[i],DAY)+shift
            cuts=[F(0)]+[F(j)-start for j in range(start//1+1,(start+h).__ceil__())]+[h]
            r0=Z/(24*h)-slope[i]*h/2
            def rate(x):return r0+slope[i]*x
            mid=sum((b-a)*rate((a+b)/2) for a,b in zip(cuts,cuts[1:]))
            left=sum((b-a)*rate(a) for a,b in zip(cuts,cuts[1:]))
            rounded=sum((b-a)*F(rnd(rate((a+b)/2)*84),84) for a,b in zip(cuts,cuts[1:]))
            assert mid==Z/24
            row.append((len(cuts)-1,abs(left-Z/24),abs(rounded-Z/24)))
        rows.append(dict(shift=str(shift),pieces=sum(x[0] for x in row),exact=24,left_max=float(max(x[1] for x in row)),round84_max=float(max(x[2] for x in row)),round84_mean=float(st.mean(x[2] for x in row))))
    return rows
if __name__=="__main__":
    print(json.dumps(dict(windows=[test(w) for w in [-1,0,1]],year=str(Y),Z=str(Z),numeric_difference=str(Z-Y),solar_grid=solar_grid()),indent=2))
