import json
w=lambda n:(n-1)%9+1
B='子丑寅卯辰巳午未申酉戌亥'; S='甲乙丙丁戊己庚辛壬癸'
idx=lambda p:next(i for i in range(60) if S[i%10]+B[i%12]==p)
ring=[1,8,3,4,9,2,7,6]
def earth(j,d):return {k:w(j+d*i) for i,k in enumerate('戊己庚辛壬癸丁丙乙')}
def evalrow(name,j,d,p,k,expected):
    e=earth(j,d); i=idx(p); anchor=e['戊己庚辛壬癸'[i//10]]; target=e[S[i%10]] if i%10 else anchor
    fly=w(e[k]+target-anchor)
    def rotate(center):
        a,t,x=[center if v==5 else v for v in (anchor,target,e[k])]
        return ring[(ring.index(x)+ring.index(t)-ring.index(a))%8]
    return dict(name=name,day=p,ju=j,direction=d,qi=k,target=expected,earth=e[k],anchor=anchor,daystem=target,numeric_fly=fly,ring_center2=rotate(2),ring_center8=rotate(8))
# Explicit day-family examples, as stated in transmitted text, not independently reconstructed dates.
rows=[evalrow('迎祥觀',5,1,'丙戌','丙',3),evalrow('鍾元亮',7,-1,'己丑','丙',9),evalrow('晏家（時亦得丁奇）',4,-1,'甲申','丁',7),evalrow('陰陽辯疑異文',7,-1,'己丑','丁',9)]
# Later manual explicitly lists the static three-qi arrangement: spring upper 8.
assert {k:earth(8,1)[k] for k in '丁丙乙'}=={'丁':5,'丙':6,'乙':7}
# Independent day-door table, not a day-qi producer: three consecutive days per palace, no center.
assert [1,2,3,4,6,7,8,9][idx('己丑')//3%8]==1
out={'rows':rows,'static_same_text':sum(x['earth']==x['target'] for x in rows[:3]),'static_variant':rows[3]['earth']==9,'day_rest_door':1,'scope':'text-rule candidates only; no independent historical dates for other examples, no fitted center policy'}
assert out['static_same_text']==3 and not out['static_variant']
print(json.dumps(out,ensure_ascii=False,sort_keys=True))
