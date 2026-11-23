#!/usr/bin/env python3
# coding: utf-8
"""P276 repo reproduction: P274 E2 tables and E1 conditional seasonal proxy.
Not historical absolute ingress dates; requires P274 script in the same branch.
"""
import csv, math, importlib.util
from pathlib import Path
import argparse
C,Y=365.2575,365.2425
Q=C/4; A,B=88.909225,93.712025

def load(path):
    spec=importlib.util.spec_from_file_location('p274',path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module
def rmse(v):return (sum(a*a for a in v)/len(v))**.5
def source_trunc4(y,sag):
    if y==0:return 0.
    cut=lambda x:math.trunc(x*10000)/10000
    x=cut(sag(y));small=cut((60.875-x)*56.0268/60.875)
    corr=x*x/121.75;half=cut(y-(corr if corr>=1e-6 else 0))
    chord=cut(math.hypot(half,small));rhalf=cut(half*60.875/chord)
    cross=cut(small*60.875/chord);corr2=(60.875-cross)**2/121.75
    return cut(rhalf+(corr2 if corr2>=1e-6 else 0))
def polyfast(t):return (5133200-(31*t+24600)*t)*t/1e8
def polyslow(t):return (4870600-(27*t+22100)*t)*t/1e8
SEASONS=(A,B,B,A);EDGES=(0,A,A+B,A+2*B,Y)
RAW=[lambda u:u+polyfast(u),lambda u:u-polyslow(B)+polyslow(B-u),
     lambda u:u-polyslow(u),lambda u:u+polyfast(A)-polyfast(A-u)]
ADJUST=[(Q-RAW[i](SEASONS[i]))/SEASONS[i] for i in range(4)]
def angle(t):
    k=3 if t>=Y else next(i for i in range(4) if EDGES[i]<=t<EDGES[i+1])
    u=t-EDGES[k]
    return k*Q+RAW[k](u)+ADJUST[k]*u
def inv(q):
    lo,hi=0.,Y
    for _ in range(70):
        m=(lo+hi)/2
        if angle(m)<q:lo=m
        else:hi=m
    return (lo+hi)/2
def cum(vals):
    s=[0]
    for v in vals[:-1]:s.append(s[-1]+v)
    return s
def write(path,rows):
    with open(path,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator='\n')
        w.writeheader();w.writerows(rows)

def run(source,out):
    m=load(source)
    red = getattr(m, 'red', None) or m.red_high
    sag = getattr(m, 'sag', None) or m.sagitta
    to_yellow = (lambda v:m.yellow_of_red(v,m.REF)) if hasattr(m, 'yellow_of_red') else m.to_yellow
    values=[]
    for i,r in enumerate(m.REF):
        hi=red(i);tr=source_trunc4(i,sag)
        values.append(dict(yellow_degree=i,source_red_old=r,high_precision_red_old=round(hi,9),
                           historical_example_trunc4_candidate=round(tr,9),
                           residual_high_old=round(hi-r,9),residual_trunc4_old=round(tr-r,9),y73_reserved=int(i==73)))
    assert source_trunc4(1,sag)==1.0865
    assert abs(rmse([v['residual_trunc4_old'] for v in values])-.0001281134)<2e-9
    rc=cum(m.RED);yc=cum(m.YELLOW)
    winter=rc[m.NAMES.index('虛')]+6+315.1075
    starts=[to_yellow(r-winter) for r in rc]
    pred=[(starts[(i+1)%28]-starts[i])%C for i in range(28)]
    rr=[]
    for i in range(28):
        rounded=round(pred[i]+1e-11,2)
        rr.append(dict(mansion=m.NAMES[i],source_width_old=m.YELLOW[i],predicted_width_old=round(pred[i],9),
                  nearest_one_fen=rounded,matches_source_fen=int(abs(rounded-m.YELLOW[i])<1e-9),
                  residual_old=round(pred[i]-m.YELLOW[i],9),special_tail='太' if m.NAMES[i]=='虛' else ''))
    assert sum(r['matches_source_fen'] for r in rr)==24
    origin=to_yellow(-winter)
    bounds={p:(yc[m.NAMES.index(star)]+offset+origin)%C for p,star,offset in m.STARTS}
    TERMS=[('冬至','星紀',4),('大寒','玄枵',6),('雨水','娵訾',2),('春分','降婁',2),
    ('穀雨','大梁',5),('小滿','實沈',6),('夏至','鶉首',5),('大暑','鶉火',4),
    ('處暑','鶉尾',5),('秋分','壽星',8),('霜降','大火',9),('小雪','析木',7)]
    ss=[]
    for i,(term,palace,mingshi) in enumerate(TERMS):
        tq=inv(i*C/12);pq=inv(bounds[palace]);phase=(55.06+pq)%60
        stem='甲乙丙丁戊己庚辛壬癸';branch='子丑寅卯辰巳午未申酉戌亥'
        n=int(phase)
        ss.append(dict(term=term,palace=palace,term_angular_old=round(i*C/12,7),palace_boundary_old=round(bounds[palace],7),
          term_elapsed_solstice_days=round(tq,7),palace_elapsed_solstice_days=round(pq,7),relative_lag_days=round(pq-tq,7),
          uniform_sun_elapsed_days=round(Y*bounds[palace]/C,7),
          uniform_vs_seasonal_day_delta=round(pq-Y*bounds[palace]/C,7),
          sexagenary_phase_conditional=stem[n%10]+branch[n%12],civil_day_fraction_conditional=round(phase%1,7),
          later_mingshi_12_lag_days=mingshi,source_role='E1_continuous_surrogate_NOT_actual_1281_day'))
    assert len(ss)==12 and all(0<r['relative_lag_days']<12 for r in ss)
    out.mkdir(parents=True,exist_ok=True)
    write(out/'P276_92节点_例算截位及第73隔离_chatgpt.csv',values)
    write(out/'P276_元史28黄宿_就近分精度校核_chatgpt.csv',rr)
    write(out/'P276_元史四正盈缩_十二次相对历元条件日_chatgpt.csv',ss)
    print('P276 E1 PASS ; 92 table nodes ; 28 nearest-fen',sum(r['matches_source_fen'] for r in rr),'/28; 12 conditional relative ingresses')
    print('Example 1 ->',source_trunc4(1,sag),'outlier 73 ->',values[73]['residual_trunc4_old'])
    print('No S1 original ink / no absolute 1281 dates / transmission E5 OPEN')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path,default=Path(__file__).resolve().parents[1]/'实验/P274_明史割圆弧矢_92黄赤率与元史全链实算_chatgpt.py')
    p.add_argument('--out',type=Path,default=Path(__file__).parent)
    a=p.parse_args();run(a.source,a.out)
