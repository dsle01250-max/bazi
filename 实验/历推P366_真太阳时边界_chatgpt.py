import numpy as np, swisseph as swe, datetime as dt
def run(year):
    days=(dt.date(year+1,1,1)-dt.date(year,1,1)).days
    jd0=swe.julday(year,1,1,0)-8/24
    E=lambda m:1440*swe.time_equ(jd0+m/1440)
    noon=np.array([E(d*1440+720) for d in range(days)])
    grid=np.arange(days*1440)
    rows=[]
    for lon in [75.78,116.4,120,135]:
        off=4*(lon-120)
        result={}
        for kind,step,shift in [('day',1440,0),('hour',120,60)]:
            ks=np.arange(-4 if kind=='day' else -40,days*1440//step+(5 if kind=='day' else 41))
            targets=ks*step-shift
            mean=targets-off
            roots=mean.astype(float)
            for _ in range(3):
                roots=np.array([m-E(r) for m,r in zip(mean,roots)])
            relevant=(roots>=0)&(roots<days*1440)
            residual=np.array([r+off+E(r)-t for r,t in zip(roots[relevant],targets[relevant])])*60
            x=roots[relevant]; kk=ks[relevant]
            pre=np.array([int(np.floor((r-1/60+off+E(r-1/60)+shift)/step)) for r in x])
            post=np.array([int(np.floor((r+1/60+off+E(r+1/60)+shift)/step)) for r in x])
            assert np.all(pre==kk-1) and np.all(post==kk)
            a=np.searchsorted(roots,grid,side='right')
            b=np.searchsorted(mean,grid,side='right')
            c=np.searchsorted(targets,grid,side='right')
            result[kind]=(int(np.sum(a!=b)),int(np.sum(a!=c)),int(relevant.sum()),float(np.max(np.abs(residual))),float(np.min((roots-mean)[relevant])),float(np.max((roots-mean)[relevant])))
        rows.append((lon,result))
    return dict(year=year,days=days,eot_min=float(noon.min()),eot_max=float(noon.max()),eot_min_date=str(dt.date(year,1,1)+dt.timedelta(days=int(noon.argmin()))),eot_max_date=str(dt.date(year,1,1)+dt.timedelta(days=int(noon.argmax()))),meanabs=float(np.mean(abs(noon))),rows=rows)
if __name__=='__main__':
    print(swe.version)
    print([run(y) for y in [1987,2025]])
