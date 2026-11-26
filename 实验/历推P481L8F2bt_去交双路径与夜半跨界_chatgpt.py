# F2bt: equivalent core executed with Python Fraction and Swiss 2.10.03.
# Assembled entry not separately run; previous historical parameters frozen.
from pathlib import Path
import runpy
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("历推P481L8F2bs_历定分定交积度与黄纬外验_chatgpt.py"))).items() if not k.startswith("__")})
coef=F(11,7303)
def run_bt(w):
    lo=(N+71*w)*Y//P;hi=(N+71*(w+1))*Y//P
    C,_,_,_=build(lo,hi,False,'midnight')
    rows=[]
    for k in range(lo,hi):
        t=k*P;sm=lerp(solar,t%Y);lm=lerp(mt,t%A);dt=t+sm+lm
        z=(t+sm+trunc(lm*202,2573))%J;p=z%(J//2)
        near=p if p<=J//4 else p-J//2
        a=dt-near;di=F(abs(near),S);sg=1 if z>=J//2 else -1
        m=dt//DAY*DAY;cm=label(ev(4*k),5)*DAY
        dmid=near-(dt-m);dciv=near-(dt-cm)
        assert m-dmid==cm-dciv==a
        for fn in (M,C):
            assert fn(dt)-fn(a)==fn(m)-fn(a)+fn(dt)-fn(m)
            assert fn(dt)-fn(a)==fn(cm)-fn(a)+fn(dt)-fn(cm)
        wrapdelta=(M(dt%A)-M(a%A))-(M(dt)-M(a))
        equal=float(di*360*S/J);raw=float(di*coef)
        fixed=float(abs(M(dt)-M(a))/84);corr=float(abs(C(dt)-C(a))/84)
        fac=360/float(Z)
        vals={n:sg*integral(x)*5.145/722 for n,x in [('equal',equal),('11_7303',raw),('11_7303_modern',raw*fac),('fixed',fixed*fac),('corrected',corr*fac)]}
        u=dt/DAY+off-.5-lon/360
        root=brentq(lambda j:pos(j)[0],u-2,u+2,xtol=1e-9);geo=pos(root)[1]
        vals['sine']=sg*math.degrees(math.asin(math.sin(math.radians(5.145))*math.sin(math.radians(equal))))
        rows.append(dict(gate=di<=preA,di=float(di),equal=equal,raw=raw,fixed=fixed,corr=corr,geo=geo,vals=vals,wrap=bool(wrapdelta),wrap_error=float(abs(wrapdelta)/84),shift=cm!=m,nearwrap=(near//(J//2)!=dmid//(J//2)),civilwrap=(near//(J//2)!=dciv//(J//2)),wrongmid=float(abs(C(dt)-C(m))/84),wrongciv=float(abs(C(dt)-C(cm))/84)))
    return rows
def metric_bt(rs):
    peak=float(F(722,120)*360/Z)
    return dict(n=len(rs),raw_fixed_mae=st.mean(abs(r['raw']-r['fixed']) for r in rs),raw_corrected_mae=st.mean(abs(r['raw']-r['corr']) for r in rs),raw_corrected_max=max(abs(r['raw']-r['corr']) for r in rs),lat_mae={k:st.mean(abs(r['vals'][k]-r['geo']) for r in rs) for k in rs[0]['vals']},original_amplitude_mae={k:st.mean(abs(r['vals'][k]*peak/5.145-r['geo']) for r in rs) for k in rs[0]['vals'] if k!='sine'})
if __name__=='__main__':
    rows=[run_bt(w) for w in [-1,0,1]]
    assert [len(r) for r in rows]==[878]*3
    assert [sum(x['gate'] for x in r) for r in rows]==[151,151,152]
    print(json.dumps(dict(windows=[dict(all=metric_bt(r),gate=metric_bt([x for x in r if x['gate']]),wrap=sum(x['wrap'] for x in r),shift=sum(x['shift'] for x in r),nearwrap=sum(x['nearwrap'] for x in r),civilwrap=sum(x['civilwrap'] for x in r),max_wrong_physical=max(x['wrongmid'] for x in r),max_wrong_civil=max(x['wrongciv'] for x in r),max_wrap=max(x['wrap_error'] for x in r)) for r in rows]),indent=2))
