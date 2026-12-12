import json
B='子丑寅卯辰巳午未申酉戌亥'; S='甲乙丙丁戊己庚辛壬癸'
b=B.index
def T(x,m): return (x+m-3)%12
def D(x): return (3-x)%12
# Printed Xingping huihai pp57–58: label above -> base address.
tabT='酉戌亥子丑寅卯辰巳午未申'; tabD='卯寅丑子亥戌酉申未午巳辰'
assert ''.join(B[T(x,0)] for x in range(12))==tabT
assert ''.join(B[D(x)] for x in range(12))==tabD
# Freeze from vol1 formula; separate textual examples in vols8,9 and Jicheng (related, not blind).
probes=[('大成8','子','丑','戌','T'),('大成9','寅','辰','卯','T'),('集成590','子','巳','寅','T'),('集成590','子','丑','寅','D')]
rows=[]
for src,m,x,y,op in probes:
 p=T(b(x),b(m)) if op=='T' else D(b(x))
 rows.append(dict(source=src,anchor=m,source_branch=x,target=y,op=op,pred=B[p]))
assert all(r['target']==r['pred'] for r in rows)
# printed pp59: full void parity selection; keep opposite as half only per Dachen8, not Huihai.
def pillar(p):
 i=next(i for i in range(60) if S[i%10]+B[i%12]==p)
 first=(i//10*10+10)%12
 return {'pillar':p,'index':i,'filled':p[1],'primary':B[(first+i%2)%12],'other':B[(first+1-i%2)%12]}
ps=[pillar(p) for p in ['壬申','丁未','戊戌','甲寅']]
assert [p['primary'] for p in ps]==list('戌卯辰子')
filled=set(p['filled'] for p in ps); primary=set(p['primary'] for p in ps)
assert filled & primary=={'戌'}
# vol8 explicit partial restoration example: 甲戌 -> 申 full, 酉 half; presence of 申 restores partially.
assert pillar('甲戌')['primary']=='申' and pillar('乙亥')['primary']=='酉'
print(json.dumps({'T_child_anchor':tabT,'D':tabD,'text_probes':rows,'pillars':ps,'overlap':sorted(filled&primary),'neither_primary_nor_filled':[x for x in B if x not in filled|primary],'fixed_T_on_vol9':B[T(b('辰'),0)],'vol8_parity':[pillar('甲戌'),pillar('乙亥')]},ensure_ascii=False,sort_keys=True))
