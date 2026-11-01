#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cross-era falsification: Song Shi 79 vs historic red/yellow tables.
Python >=3.9 stdlib Fraction, no external ephemeris. All degree numbers are
historical du, not 360-degree units. No post-hoc tuning to output tables.
"""
from fractions import Fraction as F
from math import floor
ORDER = list('斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕')
assert len(ORDER)==28
RED79=[25,'7.25','11.25','9.2572','15.5',17,'8.75',
       '16.5',12,15,'11.25','17.25','.5','10.5',
       '33.25','2.5','13.75','6.75','17.25','18.75',17,
       12,'9.25',16,'5.75','6.25','19.25','10.5']
YELLOW79=[23,7,11,'9.2572',16,18,'9.5',18,'12.75','15.5',11,
          '16.5','.5','9.75','30.5','2.5','13.25','6.75',
          '17.75',20,'18.5','12.75','9.75','16.25','5.75',6,'18.25','9.5']
RED=list(map(lambda x:F(str(x)),RED79))
YELLOW=list(map(lambda x:F(str(x)),YELLOW79))
P=sum(RED)
SEC=F('0.0072')
assert P==sum(YELLOW)==F('365.2572')
assert RED[3]==F(37,4)+SEC and YELLOW[3]==F(37,4)+SEC

# Song Shi, vol 79: 周天分 213018017 /5832 -> 100ths of degree.
# The printed full circle table 365.2572 is less precise than ephemeris
# unit modulus 213018017/583200; do not silently equate their values.
CIRCLE_SMALL=213018017
YEAR_CUMULATIVE=28613466
PRECESSION_SMALL=7937
DU_DENOMINATOR=583200
Q_TEXT=F('91.3109')
P_EPHEMERIS=F(CIRCLE_SMALL,DU_DENOMINATOR)
assert abs(P_EPHEMERIS-P)<F(1,10000)

def winter_phase():
    # 以岁差乘积年，满周天分去之；不满覆减周天分；如5832而一为分，满百为度。
    rem=(YEAR_CUMULATIVE*PRECESSION_SMALL)%CIRCLE_SMALL
    backwards=F(CIRCLE_SMALL-rem,DU_DENOMINATOR)
    # 命起赤道虚宿七度: red Dou start=0, Xu starts after Dou/Niu/Nu.
    from_dou=sum(RED[:3])+7+backwards
    return from_dou % P

def correction(x,quarter=None):
    """Conditional operational rendering of Song79 correction law.
    Input: distance d to nearest solstice or equinox, in ancient du.
    '以...减一百一度，余乘...，进位，满百为分...' -> d*(101-d)/1000.
    """
    q=P/4 if quarter is None else quarter
    t=x%P
    if quarter is None:
        sector=int(t//q)
    else:
        sector=min(int(t//q),3)
    y=t-sector*q
    if y>q:y=q
    d=min(y,q-y)
    size=d*(101-d)/1000
    return size if sector%2==0 else -size

def raw_yellow(winter_dou,quarter=None):
    t=-winter_dou
    out=[]
    for width in RED:
        out.append(width-(correction(t+width,quarter)-correction(t,quarter)))
        t+=width
    assert sum(out)==P
    return out

def round_quarter(v):
    return F(floor(4*v+F(1,2)),4)

def format_outputs(raw):
    # In both Song 79 tables Xu '九少 秒七十二' is a QUARTER + seconds.
    # Keep SEC as an exact residual in the same host mansion in every model.
    four=[v-(SEC if i==3 else 0) for i,v in enumerate(raw)]
    individual=[round_quarter(v)+(SEC if i==3 else 0)
                for i,v in enumerate(four)]
    base=[floor(4*v) for v in four]
    units=int(4*round_quarter(sum(four)))-sum(base)
    inds=sorted(range(28),key=lambda i:(4*four[i]-base[i],-i),reverse=True)
    conserved=[F(base[i]+(i in inds[:units]),4)+(SEC if i==3 else 0)
               for i in range(28)]
    assert sum(conserved)==P
    return individual,conserved,units

def mismatch(candidate):
    return [(ORDER[i],candidate[i],YELLOW[i])
            for i in range(28) if candidate[i]!=YELLOW[i]]

def validate_song77_text():
    # 《宋史》卷77《观天历》电子转录; NO SILENT emendation.
    # 西方七宿 shows 昴十一太 AND subtotal 西方82,
    # although the individual values sum to 83.
    west=[F('17.75'),F('12.75'),F('14.5'),F('11.75'),F(16),F(1),F('9.25')]
    assert sum(west)==83 and sum(west)-82==1
    print('Song77 west=83 computed vs source subtotal82; do not use as clean holdout.')

def main():
    validate_song77_text()
    print('Song79 sum red=yellow=',float(P),'ephemeris-unit circle=',float(P_EPHEMERIS))
    epoch=winter_phase()
    assert abs(float(epoch)-2.7059292866941016)<1e-11
    print('Song79 winter Dou:',float(epoch))
    a,b,n=format_outputs(raw_yellow(epoch))
    assert len(mismatch(a))==1 and [x[0] for x in mismatch(a)]==['室']
    assert len(mismatch(b))==2 and [x[0] for x in mismatch(b)]==['室','鬼']
    print('Epoch, P/4: individual',28-len(mismatch(a)),'/28; conserved',28-len(mismatch(b)),'/28; remaining units',n)
    print('Individual sum',float(sum(a)),'conserved sum',float(sum(b)))
    for alt_q in (None,Q_TEXT):
        a,b,n=format_outputs(raw_yellow(epoch,alt_q))
        assert [x[0] for x in mismatch(a)]==['室']
        assert [x[0] for x in mismatch(b)]==['室','鬼']
        print('Quadrant',float(P/4 if alt_q is None else alt_q),
              'bad individual',[x[0] for x in mismatch(a)],
              'bad conserved',[x[0] for x in mismatch(b)])
    a,b,n=format_outputs(raw_yellow(F(3)))
    assert not mismatch(a) and not mismatch(b)
    print('Sensitivity, hypothesized Dou3 rounding: individual 28/28; conserved 28/28, NOT provenance proved.')
    print('PASS: unretuned cross-era tests complete. Historical interpretation remains conditional.')
if __name__=='__main__':main()
