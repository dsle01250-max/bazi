# GZ556 consolidation of actual Python blocks; not independently CLI-run.
import swisseph as s
from collections import Counter
from math import lcm
jd=lambda y,m,d:int(s.julday(y,m,d,12,s.JUL_CAL))
rev=lambda j:s.revjul(j,s.JUL_CAL)[:3]
H=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
B=jd(930,10,3)
for y,m,d,I in [(1094,1,19,158492),(1113,1,15,165428),(1129,2,12,171300),(1268,8,6,222245)]:
 j=jd(y,m,d);print(y,j,I,j-I,rev(j-I),rev(j-I+1),j%7,(j+49)%60);assert j-I==1962168
for delta in [0,30,59,89]:
 j=jd(1094,1,19)+delta;print("X37",rev(j),H[(3+j-B)%28],(j+49)%60,j%7)
for y in [1094,1129,1133,1206]:print("year",y,H[(H.index("胃")+y-1094)%28])
tab=["虚室奎胃毕参鬼星翼角氐心","危壁娄昴觜井柳张轸亢房尾","室奎胃毕参鬼星翼角氐心箕","壁娄昴觜井柳张轸亢房尾斗","奎胃毕参鬼星翼角氐心箕牛","娄昴觜井柳张轸亢房尾斗女","胃毕参鬼星翼角氐心箕牛虚","昴觜井柳张轸亢房尾斗女危","毕参鬼星翼角氐心箕牛虚室","觜井柳张轸亢房尾斗女危壁","参鬼星翼角氐心箕牛虚室奎","井柳张轸亢房尾斗女危壁娄","鬼星翼角氐心箕牛虚室奎胃","柳张轸亢房尾斗女危壁娄昴","星翼角氐心箕牛虚室奎胃毕","张轸亢房尾斗女危壁娄昴觜","翼角氐心箕牛虚室奎胃毕参","轸亢房尾斗女危壁娄昴觜井","角氐心箕牛虚室奎胃毕参鬼","亢房尾斗女危壁娄昴觜井柳","氐心箕牛虚室奎胃毕参鬼星","房尾斗女危壁娄昴觜井柳张","心箕牛虚室奎胃毕参鬼星翼","尾斗女危壁娄昴觜井柳张轸","箕牛虚室奎胃毕参鬼星翼角","斗女危壁娄昴觜井柳张轸亢","牛虚室奎胃毕参鬼星翼角氐","女危壁娄昴觜井柳张轸亢房","虚室奎胃毕参鬼星翼角氐心","危壁娄昴觜井柳张轸亢房尾"]
J=[x for x in H if x!="牛"];full=list("翼角氐心箕女室娄昴觜鬼星")
pairs=[]
for m in range(12):
 for d in range(1,31):
  a=H[(H.index(tab[0][m])+d-1)%28];b=J[(J.index(full[m])+d-15)%27]
  assert a==tab[d-1][m];pairs.append((H.index(a),H.index(b)))
print("equal",sum(a==b for a,b in pairs),"offset",Counter((a-b)%28 for a,b in pairs))
for sh in [-2,-1,0,1,2]:
 print("month shift",sh,sum(tab[d-1][m]==J[(J.index(full[(m+sh)%12])+d-15)%27] for m in range(12) for d in range(1,31)))
for seq,start in [(H,list(tab[0])),(J,[J[(J.index(f)-14)%27] for f in full])]:
 print("jumps",len(seq),[(n,Counter((seq.index(start[(m+1)%12])-seq.index(start[m])-n)%len(seq) for m in range(12))) for n in [29,30]])
print("930 9/9",tab[8][8],J[(J.index(full[8])+9-15)%27],"房","翼")
print("CRT",len({(d%60,(3+d)%28) for d in range(420)}),lcm(60,28))
pal=[("狮",[("星",4),("张",4),("翼",1)]),("女",[("翼",3),("轸",4),("角",2)]),("秤",[("角",2),("亢",4),("氐",3)]),("蝎",[("氐",1),("房",4),("心",4)]),("弓",[("尾",4),("箕",4),("斗",1)]),("摩",[("斗",3),("女",4),("虚",2)]),("瓶",[("虚",2),("危",4),("室",3)]),("鱼",[("室",1),("壁",4),("奎",4)]),("羊",[("娄",4),("胃",4),("昴",1)]),("牛",[("昴",3),("毕",4),("觜",2)]),("婬",[("觜",2),("参",4),("井",3)]),("蟹",[("井",1),("鬼",4),("柳",4)])]
feet=Counter();opts={}
for p,ls in pal:
 assert sum(n for h,n in ls)==9
 for h,n in ls:feet[h]+=n;opts.setdefault(h,[]).append(p)
assert len(feet)==27 and set(feet.values())=={4}
print("feet",sum(feet.values()),[(h,o) for h,o in opts.items() if len(o)>1])
# Provisional same-palace Ziqi reading; no absolute angle fit. Date windows are intentionally wide controls.
lo=jd(1178,1,1)-jd(1094,2,17);hi=jd(1178,3,31)-jd(1094,1,19)
print("range",lo,hi)
for p in [10228,10227.1792,29*365.2425,3232.093674]:
 a=[(360*d/p+180)%360-180 for d in range(lo,hi+1)]
 print("period",p,min(a),max(a),min(abs(x) for x in a),sum(abs(x)<30 for x in a),len(a))
# 30-degree fixed shared palace is an explicit control, not established historical boundary contract.
