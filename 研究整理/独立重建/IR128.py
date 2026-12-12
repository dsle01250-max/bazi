import json
S='甲乙丙丁戊己庚辛壬癸'
A='火孛木金土月水炁計羅'
E='木火土金水'
physical={'火':'火','孛':'水','木':'木','金':'金','土':'土','水':'水','炁':'木','計':'土','羅':'火'}
def K(i): return (i+6)%10
def O(i): return (i+7-i%2*2)%10
def controls(a,b): return (E.index(b)-E.index(a))%5==2
rows=[]
for i,s in enumerate(S):
 k=K(i); o=O(i); ko=O(k)
 assert ko==K(o)
 assert controls(E[k//2], E[i//2]) and controls(E[ko//2],E[o//2])
 assert k%2==i%2 and o%2!=i%2
 p,q=A[ko],A[o]
 r=None if p not in physical or q not in physical else controls(physical[p],physical[q])
 rows.append(dict(stem=s,kill=S[k],officer=S[o],kill_officer=S[ko],actor=p,target=q,physical_controls=r))
# Textual examples in Xingxue dacheng vol.8; table of five inopportune hours in Shiqie vol.15.
assert [(r['actor'],r['target']) for r in rows if r['stem'] in '甲庚']==[('金','炁'),('羅','金')]
assert ''.join(r['kill'] for r in rows)=='庚辛壬癸甲乙丙丁戊己'
# Competing mapping: ten-stem relationship vs ordinary stellar elemental labels (moon unspecified).
result={'rows':rows,'symbolic_controls':len(rows),'physical_controls':sum(r['physical_controls'] is True for r in rows),'physical_noncontrols':sum(r['physical_controls'] is False for r in rows),'physical_unknown':sum(r['physical_controls'] is None for r in rows),'text_examples':2,'five_inopportune_hours':10,'scope':'conditional extrapolation, not ephemeris or historical blind test'}
print(json.dumps(result,ensure_ascii=False,sort_keys=True))
