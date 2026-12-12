import json
# One version each: Yuanhai static membership, Sanming initial seasonal durations.
H={'寅':'甲丙戊','卯':'乙','辰':'戊乙癸','巳':'丙戊庚','午':'丁己','未':'己丁乙','申':'庚壬戊','酉':'辛','戌':'戊辛丁','亥':'壬甲','子':'癸','丑':'己癸辛'}
D={'寅':[('艮土',5),('丙',5),('甲',20)],'卯':[('甲',7),('乙',23)],'辰':[('乙',7),('壬',5),('戊',18)],'巳':[('戊',7),('庚',5),('丙',18)],'午':[('丙',7),('丁',23)],'未':[('丁',7),('甲',5),('己',18)],'申':[('坤土',5),('壬',5),('庚',20)],'酉':[('庚',7),('辛',23)],'戌':[('辛',7),('丙',5),('戊',18)],'亥':[('戊',5),('甲',5),('壬',20)],'子':[('壬',7),('癸',23)],'丑':[('癸',7),('庚',5),('己',18)]}
assert all(sum(n for _,n in d)==30 for d in D.values())
def ruler(b,offset):
    for x,n in D[b]:
        if offset<n:return x
        offset-=n
    raise ValueError
# Do not normalize 艮/坤 to 戊/己; here only explicit counterexamples, not a similarity score.
probe=[('卯',0,'甲'),('卯',7,'乙'),('午',0,'丙'),('午',7,'丁'),('亥',0,'戊'),('亥',5,'甲'),('亥',10,'壬')]
assert all(ruler(b,t)==v for b,t,v in probe)
assert any(ruler(b,t) not in H[b] for b,t,_ in probe)
assert '己' in H['午'] and '己' not in {v for v,n in D['午']}
# Ptolemy I.17, I.20: Aries fixed domicile Mars, Egyptian bounds.
terms=[('Jupiter',6),('Venus',6),('Mercury',8),('Mars',5),('Saturn',5)]
arr=[p for p,n in terms for _ in range(n)]
assert len(arr)==30 and len(set(arr))==5
# Same author Star Studies: 心 (卯): day fire, night moon. A role lookup not a celestial ephemeris.
# Two labels are transcribed rule outputs; do not claim an independent historical prediction.
res={'scope':'text-rule type check; nominal days and degrees, no ephemeris or historical end-to-end claim','probes':[{'branch':b,'offset0':t,'static':H[b],'active':ruler(b,t),'in_static':ruler(b,t) in H[b]} for b,t,_ in probe],'aries':{'domicile':'Mars','bounds_at_5_6_12_20_25':[arr[k] for k in (5,6,12,20,25)],'domicile_equals_bound_degree_bins':arr.count('Mars')},'xingxue_heart':{'address':'心宿/卯宫','day':'火','night':'月'}}
print(json.dumps(res,ensure_ascii=False,sort_keys=True))
