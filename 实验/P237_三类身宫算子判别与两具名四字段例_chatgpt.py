#!/usr/bin/env python3
"""P237 conditional algebra, NOT a historical verdict.

Branch indices: 子0 丑1 寅2 卯3 辰4 巳5 午6 未7 申8 酉9 戌10 亥11.
F0/F1/F2 from frozen P231; body hypotheses:
 D: lunar location directly; L: lunar placement rotated until the 酉 anchor;
 A: exact opposite of the birth-chart 命宮.
All comparisons require common 12-branch coordinate system and orientation.
"""
import itertools
BR='子丑寅卯辰巳午未申酉戌亥'
N={x:i for i,x in enumerate(BR)}

def plate(s,l,h,r,model):
    if model=='F0': return (s+3-h)%12,(l+9-h)%12
    if model=='F1': return (s+r-h)%12,(l+9-h)%12
    if model=='F2': return (s+r-h)%12,(l+r+6-h)%12
    raise ValueError(model)

def theories(s,l,h,r=3,model='F0'):
    m,b=plate(s,l,h,r,model)
    return {'M':m,'D':l,'L':b,'A':(m+6)%12}

def count_equivalences():
    counts={'all_distinct':0,'exactly_two_equal':0,'all_equal':0,'D_L':0,'D_A':0,'L_A':0}
    for s,l,h in itertools.product(range(12),repeat=3):
        v=theories(s,l,h)
        bs=[v[x] for x in ('D','L','A')]
        groups=len(set(bs))
        if groups==3:counts['all_distinct']+=1
        elif groups==2:counts['exactly_two_equal']+=1
        else:counts['all_equal']+=1
        for a,b in [('D','L'),('D','A'),('L','A')]:
            if v[a]==v[b]:counts[a+'_'+b]+=1
        assert (v['D']==v['L'])==(h==9)          # 卯 anchor in M and 酉 anchor in B
        assert (v['L']==v['A'])==(l==s)          # only if Moon/Sun same branch
        assert (v['D']==v['A'])==(l==(v['M']+6)%12)
    assert counts=={'all_distinct':1320,'exactly_two_equal':396,
                    'all_equal':12,'D_L':144,'D_A':144,'L_A':144},counts
    return counts

# Same-book printed astronomical examples, not independent source-verified births.
CASES=[('虞學士 卷11', '酉','戌','午','午','乙未四月二十九日午時', 'M explicit'),
       ('蔡樞密 卷12', '子','寅','申','未','己丑十二月二十七日申時', 'M inferred from heading 未宮論')]

def run():
    print('P237 ALGEBRAIC BODY ROLE IDENTIFIABILITY; source grade E2, physical originals S1 unverified')
    print('BRANCHES 子0 丑1 寅2 卯3 辰4 巳5 午6 未7 申8 酉9 戌10 亥11')
    print('N_TEST=12^3=1728; selected r=卯 only as conditional baseline')
    c=count_equivalences(); print('COUNTS',c)
    for name,s,l,h,m,date,tag in CASES:
        si,li,hi,mi=map(N.__getitem__,(s,l,h,m))
        print('\nCASE',name,'birth',date,'M-source',tag)
        print('INPUT S='+s+' L='+l+' H='+h+' M_reported='+m)
        for r in ('寅','卯','辰'):
            arr=[]
            for model in ('F0','F1','F2'):
                mm,bb=plate(si,li,hi,N[r],model)
                arr.append(f'{model}:M{BR[mm]}/B{BR[bb]}')
            print('conditional sunrise R='+r+' | '+' '.join(arr))
        v=theories(si,li,hi,r=3)
        print('IF r=卯, three B hypotheses: D(直接月宫)='+BR[v['D']]
              +' L(月锚至酉)='+BR[v['L']]+' A(命对宫)='+BR[v['A']])
        assert v['M']==mi
        assert len({v['D'],v['L'],v['A']})==3
    print('\nE1 PASS: two four-field examples are discriminating for body definition if independent B obtained.')
    print('HISTORICAL MISSING: original B and original source image S1; R for each historical date is not established independently.')
    print('E3 independent birth not verified; E4 five complete fields=0; transmission E5 OPEN.')

if __name__=='__main__':run()
