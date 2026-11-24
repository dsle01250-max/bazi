# P325: reproducible modern geocentric phase benchmark, not original Qintian corrections.
import swisseph as swe
from scipy.optimize import brentq
import math,json,statistics
solar=[(956,2,14,"17:11:45",1819),(956,8,9,"00:08:26",1816),(957,2,2,"18:39:45",1813),(957,7,29,"17:04:35",1810),(958,1,22,"18:13:32",1807),(958,6,19,"23:06:54",1805),(958,7,19,"08:34:18",1804),(958,12,13,"09:50:52",1802),(959,6,9,"05:22:03",1799),(959,12,3,"00:08:45",1796),(960,5,28,"06:15:21",1793),(960,11,21,"15:44:42",1790),(961,5,17,"08:48:53",1787),(961,11,11,"03:56:16",1784),(962,4,7,"09:34:49",1781),(962,5,6,"18:15:23",1781),(962,10,1,"15:31:30",1778)]
lunar=[(956,2,28,"17:36:42",1819),(956,8,24,"06:28:59",1816),(957,1,18,"21:48:41",1813),(957,7,14,"15:59:57",1810),(958,1,8,"12:57:28",1807),(958,7,3,"20:42:11",1804),(958,12,28,"23:17:44",1801),(959,6,23,"08:40:46",1798),(959,12,18,"02:15:57",1795),(960,5,13,"18:37:52",1793),(960,6,12,"01:18:14",1792),(960,11,6,"07:06:47",1790),(961,5,3,"09:36:58",1787),(961,10,26,"13:41:49",1784),(962,4,22,"18:16:53",1781),(962,10,16,"03:00:36",1778)]
F=720000;Y=262976040;M=21262028;N=72698457;A=N*Y;P=A-A%M
J0=int(swe.julday(960,12,21,12,swe.GREG_CAL))
origin=J0-A//F
offset=114.3/15
def gz(j):
    i=(j+49)%60
    return "甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12]
rows=[]
for typ,group in [('S',solar),('L',lunar)]:
    for y,m,d,t,dt in group:
        h,mi,sec=map(int,t.split(':'))
        greatest=swe.julday(y,m,d,h+mi/60+sec/3600,swe.JUL_CAL)
        target=0 if typ=='S' else 180
        def fn(j):
            l=swe.calc(j,swe.MOON,swe.FLG_MOSEPH)[0][0]
            s=swe.calc(j,swe.SUN,swe.FLG_MOSEPH)[0][0]
            return (l-s-target+180)%360-180
        root=brentq(fn,greatest-0.5,greatest+0.5,xtol=1e-9)
        local=root+0.5-dt/86400+offset/24
        meanbase=origin+P//F+(P%F)/F
        shift=M/2 if typ=='L' else 0
        k=round((local-meanbase-shift/F)/(M/F))
        p=P+k*M+int(shift)
        mean=origin+p//F+(p%F)/F
        res=(local-mean)*24
        maxdiff=(greatest-root)*1440
        jd=int(math.floor(local))
        rows.append(dict(type=typ,jul=f"{y:04}-{m:02}-{d:02}",td=t,deltaT=dt,mean_k=k,mean_day=math.floor(mean),mean_hour=round((mean%1)*24,5),root_tt=round(root,9),local_day=jd,local_hour=round((local%1)*24,5),gz=gz(jd),corr_h=round(res,5),greatest_minus_phase_min=round(maxdiff,5)))
assert len(rows)==33
print(swe.version,J0,len(rows))
for typ in ['S','L']:
    a=[r for r in rows if r['type']==typ]
    print(typ,len(a),min(r['corr_h'] for r in a),max(r['corr_h'] for r in a),statistics.mean(abs(r['corr_h']) for r in a),max(abs(r['greatest_minus_phase_min']) for r in a))
print(json.dumps(rows,ensure_ascii=False,indent=2))
