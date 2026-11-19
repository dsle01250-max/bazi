#!/usr/bin/env python3
"""P80 Jupiter Y77 stability; stdlib; optional frozen CBETA T1308 XML path.
No replacement of ancient evidence or proof of historical source lineage.
"""
import sys,hashlib,re
from pathlib import Path
SHA="9f2662b004d4c7b0f00876cd05632f2dc03fb7de"
STRICT=[(0,269,5),(1,274,17),(3,283,41),(5,292,65)]
SIX=[(0,269,5),(1,274,17),(2,278,29),(3,283,41),(4,289,53),(5,292,65)]
W=[17,13,14,11,16,1,10,30,3,14,7,19,19,19,13,9,16,5,5,17,10,23,8,11,10,18,17,10]
N="奎婁胃昴畢觜參井鬼柳星張翼軫角亢氐房心尾箕斗牛女虛危室壁"
S={n:sum(W[:i]) for i,n in enumerate(N)}
QUOTES={
 5:["二十四退斗一留"],
 17:["二十九退斗六留"],
 29:["退斗","四日斗十留"],
 41:["八退斗十五留"],
 53:["牛十二退斗斗二十一留"],
 65:["二十九留女四","十六退牛一"],
 77:["四留女九","二十四日退斗六留","留牛女女虛"]
}
def validate(path):
  raw=Path(path).read_bytes()
  got=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()
  assert got==SHA,got
  part=raw.decode("utf-8").split("歲星，",1)[1].split("營惑，",1)[0]
  p=[m.group(2) for m in re.finditer(r'<p xml:id="([^"]+)">([\s\S]*?)</p>',part) if '<note place="inline">' in m.group(2)]
  assert len(p)==83
  for yr,qs in QUOTES.items():
    flattened=re.sub(r"<[^>]+>","",p[yr-1])
    assert all(q in flattened for q in qs),(yr,qs)
  assert "beg" not in p[76],"Y77 now has apparatus: audit"
  assert "八十二日半退十一度" in re.sub(r"\s+","",re.sub(r"<[^>]+>","",part[:1800]))
  print("PINNED_SOURCE_VERIFIED",got)
def fit(data,x0):
  mx=sum(a for a,_,_ in data)/len(data)
  my=sum(b for _,b,_ in data)/len(data)
  slope=sum((a-mx)*(b-my) for a,b,_ in data)/sum((a-mx)**2 for a,_,_ in data)
  return my+slope*(x0-mx)
def main():
  if len(sys.argv)>1:validate(sys.argv[1])
  else:print("FROZEN_INPUTS_ONLY")
  assert sum(W)==365 and (S["斗"],S["牛"],S["女"])==(268,291,299)
  original=S["斗"]+6
  bull=S["牛"]+6
  start=S["女"]+9
  assert (original,bull,start)==(274,297,308)
  p4=fit(STRICT,6)
  p6=fit(SIX,6)
  assert abs(p4-296.66101694915255)<1e-9
  assert abs(p6-297.3333333333333)<1e-9
  loo=[b-fit([z for j,z in enumerate(STRICT) if j!=i],a) for i,(a,b,_) in enumerate(STRICT)]
  exp=[-.5,.3421052631579,.0952380952381,-.3571428571429]
  assert all(abs(a-b)<1e-8 for a,b in zip(loo,exp))
  w=[fit([z for j,z in enumerate(SIX) if j!=i],6) for i in range(6)]
  assert abs(min(w)-296.6081081081081)<1e-8 and abs(max(w)-298.2)<1e-8
  assert [(n,S[n]+6) for n in N if W[N.index(n)]>=6 and (S[n]+6-start)==-11]==[("牛",297)]
  assert (original-start,bull-start)==(-34,-11)
  for name,pred in [("strict4",p4),("six",p6),("y65_one_cycle",292+365/83),("y5_six_cycles",269+6*365/83)]:
    print(name,"forecast",pred,"dou6_residual",original-pred,"niu6_residual",bull-pred)
  print("STRICT_FOUR_LOO",loo,"SIX_OMISSION_RANGE",min(w),max(w))
  print("NOT_MANUSCRIPT_VERIFIED ; YEAR22/33 UNRESOLVED ; ZERO_POINT_OPEN")
  print("ASSERTIONS_PASS")
if __name__=="__main__":main()
