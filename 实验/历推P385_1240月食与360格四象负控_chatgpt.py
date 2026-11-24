# P385 | ChatGPT-Web | Python 3 + swisseph 2.10.03
from collections import Counter
import swisseph as s
J=1962169+212105-1
assert J==2174273
flag,t=s.lun_eclipse_when(J-3,s.FLG_MOSEPH)
assert flag&s.ECL_TOTAL
modern=[s.revjul(t[i]+9/24,s.JUL_CAL)[3] for i in [2,0,3]]
assert int(t[0]+9/24+.5)==J
old=[6047,7089,8142]
print(flag,t[0],modern,[(a*24/10000-b)*60 for a,b in zip(old,modern)])
print('duration min',(old[-1]-old[0])*24*60/10000,(modern[-1]-modern[0])*60)
# Reconstructed slot starts; editorial candidate, not raw manuscript.
starts=[(15,'牛'),(23,'女'),(34,'虛'),(44,'危'),(61,'室'),(78,'壁'),(88,'奎'),(105,'婁'),(118,'胃'),(132,'昴'),(143,'畢'),(159,'觜'),(160,'參'),(170,'井'),(199,'鬼'),(201,'柳'),(215,'星'),(222,'張'),(241,'翼'),(259,'軫'),(278,'角'),(291,'亢'),(300,'氐'),(316,'房'),(321,'心'),(325,'尾'),(342,'箕'),(352,'斗')]
widths={n:(starts[(i+1)%28][0]-v)%360 for i,(v,n) in enumerate(starts)}
maxima=[8,11,10,17,17,10,17,13,14,11,16,1,10,30,2,14,7,19,19,19,13,9,16,5,4,17,10,23]
assert sum(widths.values())==360 and sum(maxima)==362
print(widths,[(n,widths[n],m) for (_,n),m in zip(starts,maxima) if widths[n]!=m])
def label(k):
    x,n=min(starts,key=lambda item:(k-item[0])%360)
    return n,(k-x)%360+1
raw=list(zip('斗牛女危危室奎婁胃昴畢參井井柳張張翼軫角氐氐尾箕',[9,1,8,2,17,15,3,1,3,4,8,6,12,27,10,4,19,16,12,8,11,16,6,4]))
pred=[label(k) for k in range(0,360,15)]
assert sum(a==b for a,b in zip(raw,pred))==20
print('anchor mismatches',[(i,a,b) for i,(a,b) in enumerate(zip(raw,pred)) if a!=b])
arcs=[(starts[(i+7)%28][0]-starts[i][0])%360 for i in range(28)]
assert [arcs[i] for i in [20,27,6,13]]==[74,96,82,108]
assert sum(arcs)==7*360 and arcs.count(90)==1
print(min(arcs),max(arcs),sum(abs(x-90) for x in arcs)/28,Counter(arcs))
