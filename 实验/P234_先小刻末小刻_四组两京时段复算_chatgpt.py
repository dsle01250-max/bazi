#!/usr/bin/env python3
"""P234: exact/range tests for early-small vs late-small 100-ke clock labels.
Fraction arithmetic. No ephemeris. Hypothesis tests, NOT 1447 mechanism proof.
Source candidates: Sanming tonghui ch2; Gujin shu ch2; Wudai huiyao ch10.
"""
from fractions import Fraction as F
DAY=F(86400); KE=DAY/100; SMALL=KE/6
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
LABELS=('初','一','二','三','四')
ROWS=(('南京冬至',('辰','初','初'),('申','正','四'),41),
      ('南京夏至',('寅','正','四'),('戌','初','初'),59),
      ('北京冬至',('辰','初','一'),('申','正','二'),38),
      ('北京夏至',('寅','正','二'),('戌','初','一'),62))

def bucket(label, model):
    z,half,part=label
    base=F((23+2*BRANCHES.index(z))%24)*3600+(3600 if half=='正' else 0)
    idx=LABELS.index(part)
    if model=='EARLY':
        return (base+(SMALL if idx==0 else SMALL+(idx-1)*KE),base+(SMALL if idx==0 else SMALL+idx*KE)) if idx !=0 else (base,base+SMALL)
    if model=='LATE':
        return (base+idx*KE,base+(idx+1)*KE) if idx<4 else (base+4*KE,base+4*KE+SMALL)
    raise ValueError(model)

def clock(x):
    assert x.denominator == 1, x
    n=int(x);return f'{n//3600:02}:{n//60%60:02}:{n%60:02}'

def overlap(a,b):
    v=(max(a[0],b[0]),min(a[1],b[1]))
    return v if v[0]<v[1] else None

def exact(r,s,k):
    dur=F(k)*KE
    possible=overlap(r,(s[0]-dur,s[1]-dur))
    if possible is None:return None
    return possible,(possible[0]+dur/2,possible[1]+dur/2)

def fixed_noon_witness(r,s,k,noon=F(12*3600)):
    # If time of midpoint is specified, sunset=2*noon-sunrise and rounded integer ke.
    rs=overlap(r,(2*noon-s[1],2*noon-s[0]))
    if rs is None: return None
    d_lo=F(k)-F(1,2);d_hi=F(k)+F(1,2)
    # Duration = 2(noon-rise); 1 ke = KE sec.
    possible=overlap(rs,(noon-d_hi*KE/2,noon-d_lo*KE/2))
    if possible is None:return None
    mid=(possible[0]+possible[1])/2
    return mid,2*noon-mid,F(2*noon-2*mid)/KE

def window(a):
    return '['+clock(a[0])+','+clock(a[1])+')' if a else 'EMPTY'

def main():
    print('P234 exact Fraction: early-small vs late-small + exact/rounded ke + independent 12 noon control')
    assert KE==864 and SMALL==144
    for model in ('EARLY','LATE'):
        noons={}; flags=[]
        print('\nMODEL',model)
        for id,r,s,k in ROWS:
            rs=bucket(r,model);ss=bucket(s,model)
            exact_data=exact(rs,ss,k)
            witness=fixed_noon_witness(rs,ss,k)
            assert exact_data is not None
            noon=exact_data[1];noons[id]=noon
            flags.append(witness is not None)
            print(f'{id}: sunrise={window(rs)} sunset={window(ss)} exact-noon={window(noon)} rounded noon=12 witness={"YES" if witness else "NO"}',end='')
            if witness:print(f' rise={clock(witness[0])} set={clock(witness[1])} actual_ke={float(witness[2]):.6f}')
            else:print()
        assert noons['南京冬至']==noons['南京夏至']
        assert noons['北京冬至']==noons['北京夏至']
        if model=='EARLY':
            assert noons['南京冬至']==(F(11*3600+55*60+12),F(11*3600+57*60+36))
            assert noons['北京冬至']==(F(11*3600+43*60+12),F(11*3600+50*60+24))
            assert flags==[True,True,False,False],flags
        else:
            assert noons['南京冬至']==(F(12*3600+2*60+24),F(12*3600+4*60+48))
            assert noons['北京冬至']==(F(11*3600+55*60+12),F(12*3600+2*60+24))
            assert flags==[True,True,True,True],flags
        print('MODEL_PASS',model, 'two-season identical noon by city; 12:00 rounded flags=',flags)
    print('P234 PASS: 8 exact interval satisfiable, 6/8 rounded-noon12 feasible, conditional on mappings and ke round-nearest; E3 historical usage NOT_PROVEN')

if __name__=='__main__':main()
