import json
B='子丑寅卯辰巳午未申酉戌亥'; seq='戊己庚辛壬癸丁丙乙'
# Read NCL06625A L1573-77 as printed electronic reading; unverified manuscript glyphs.
anchors=dict(zip([1,11,21,31,41,51,61,62,63],'申戌子寅辰午申未午'))
def yin_age(n,d): return (8+d*(n-1))%12
def rot(a,y,x): return B[(a+B.index(x)-B.index(y))%12]
rows=[{'age':n,'text':v,'reverse':B[yin_age(n,-1)],'forward':B[yin_age(n,1)]} for n,v in anchors.items()]
scores={s:sum(r[s]==r['text'] for r in rows) for s in ('reverse','forward')}
assert scores=={'reverse':9,'forward':3}
# 63-year example: 丁巳太歲, 丁未/癸丑 are double-mountain addresses 未/丑.
ref={'未':'申','丑':'寅'}
example={str(d):{x:rot(yin_age(63,d),'巳',x) for x in ref} for d in (-1,1)}
assert example['-1']==ref and example['1']!=ref
# Apply frozen rules to Zhong: cross-text conditional age26.
zhong={str(d):{'age':B[yin_age(26,d)],'午':rot(yin_age(26,d),'寅','午'),'丁(未)':rot(yin_age(26,d),'寅','未')} for d in (-1,1)}
# Taixuan parallel variants (related text, not independent events).
def earth(j,d,k):return (j+d*seq.index(k)-1)%9+1
parallel=[{'case':'晏家','version':'筮篋','ju':4,'direction':-1,'day_qi':'丁','hour_qi':'丁','target':7},{'case':'晏家','version':'太玄','ju':7,'direction':-1,'day_qi':'丁','hour_qi':'乙','target':7},{'case':'迎祥觀','version':'太玄','ju':5,'direction':1,'day_qi':'丙','hour_qi':'乙','target':3}]
for r in parallel:r['day_static']=earth(r['ju'],r['direction'],r['day_qi']);r['match']=r['day_static']==r['target']
assert [r['match'] for r in parallel]==[True,False,True]
# Tongzong alternate day-branch ju combined with static qi, diagnostic only.
prior=[('迎祥觀','戌',1,'丙',3),('鍾元亮','丑',-1,'丙',9),('晏家','申',-1,'丁',7),('陰陽辯疑異文','丑',-1,'丁',9)]
branch_ju=[2,6,1,8,4,9]*2
negative=[{'name':n,'ju':branch_ju[B.index(b)],'qi':k,'target':t,'prediction':earth(branch_ju[B.index(b)],d,k)} for n,b,d,k,t in prior]
print(json.dumps({'age_anchors':rows,'scores':scores,'age63_reference':ref,'age63_predictions':example,'zhong_conditional':zhong,'related_versions':parallel,'branch_ju_hybrid':negative,'scope':'electronic text rule examples; related witnesses, not independently dated events; no proof of historical predictive efficacy'},ensure_ascii=False,sort_keys=True))
