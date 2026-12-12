"""IR138: historical state labels and lunar-lodge group interfaces.
Partial electronic readings are not repaired to match a model.
No empirical claims about individuals or physical effects.
"""
import json
from math import factorial
B='子丑寅卯辰巳午未申酉戌亥'
S='甲乙丙丁戊己庚辛壬癸'
# 筮篋卷13, 2314–2352: explicit legible branch characters, not completed triads.
raw=dict(zip(S,['亥卯','午寅戌','寅戌','酉巳丑','寅午戌','寅午戌未巳','巳酉丑','申子辰','申子辰','亥卯未']))
starts=dict(zip(S,'亥午寅酉寅酉巳子申卯'))
element=dict(zip(S,'木木火火土土金金水水'))
# Control: all stems share their element's forward phase; fire-earth convention.
forward_starts={'木':'亥','火':'寅','土':'寅','金':'巳','水':'申'}
def triad(start,d):return ''.join(B[(B.index(start)+d*k)%12] for k in (0,4,8))
def check(obs,pred):
    a,b=set(obs),set(pred)
    return {'prediction':pred,'exact':a==b,'subset':a<=b,'missing':''.join(x for x in pred if x not in a),'extra':''.join(x for x in obs if x not in b)}
rows=[]
for i,s in enumerate(S):
    rows.append({'stem':s,'observed':raw[s],'yin_yang':check(raw[s],triad(starts[s],1 if i%2==0 else -1)), 'element_forward':check(raw[s],triad(forward_starts[element[s]],1))})
score={k:{q:sum(r[k][q] for r in rows) for q in ('exact','subset')} for k in ('yin_yang','element_forward')}
assert score=={'yin_yang':{'exact':7,'subset':9},'element_forward':{'exact':3,'subset':5}}
# Four-direction lodge groups from 筮篋13 and 肘後下; compare with 運氣論奥 four-lodge crossing groups.
directional={'木':'角亢氐房心尾箕','火':'井鬼柳星張翼軫','金':'奎婁胃昴畢觜參','水':'斗牛女虛危室壁'}
cross={'木':'危室柳鬼','火':'牛女奎壁','土':'心尾角軫','金':'亢氐昴畢','水':'張翼婁胃'}
assert len(set(''.join(directional.values())))==28
assert len(set(''.join(cross.values())))==20
matrix={e:{d:len(set(h)&set(g)) for d,g in directional.items()} for e,h in cross.items()}
assert sum(matrix[e][e] for e in directional)==2
# Stem union: ordinary stem element + pair assigned to same transformation element.
comb={'木':'丁壬','火':'戊癸','土':'甲己','金':'乙庚','水':'丙辛'}
attested={'木':'丁壬甲乙','火':'戊癸丙丁','土':'甲己戊','金':'乙庚辛','水':'丙辛壬癸'}
union={e:check(attested[e],''.join(dict.fromkeys(p+''.join(s for s in S if element[s]==e)))) for e,p in comb.items()}
assert all(r['exact'] for r in union.values())
# IR137 previous table, not new textual evidence: permutations retain total.
weights=[81,64,34,41,49,29,26,36]
print(json.dumps({'stem_rows':rows,'scores':score,'lodge_intersections':matrix,'same_element_lodge_overlap':2,'same_element_lodge_denominator':16,'stem_union':union,'prior_weight_check':{'sum':sum(weights),'permutations_preserving_sum':factorial(8)},'scope':'conditional textual reconstruction; no historical transmission or empirical efficacy claim'},ensure_ascii=False,sort_keys=True,indent=2))
