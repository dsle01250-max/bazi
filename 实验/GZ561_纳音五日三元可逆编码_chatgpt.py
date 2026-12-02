# GZ561: actual executed Python arithmetic blocks consolidated; uploaded wrapper not separately CLI-run.
from collections import Counter
S="甲乙丙丁戊己庚辛壬癸"; B="子丑寅卯辰巳午未申酉戌亥"
# 五行精纪 卷一 L365–423, elemental endings of 30 consecutive paired entries
ref="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"
assert len(ref)==30
N=[x for x in ref for _ in range(2)]
t=[6,7,4,5,2,3]*2
mp={1:"土",3:"火",5:"水",7:"金",9:"木"}
def native(i,T=t):
    return mp.get((T[i%12]-i%10)%10+1,"?")
def pair(i):
    return {1:"木",2:"金",3:"水",4:"火",0:"土"}[((i%10)//2+1+(i%6)//2+1)%5]
def gz(i):return S[i%10]+B[i%12]
sh={}
for k0 in (0,30):
    for j in range(15):
        i=(k0+8*j)%60
        sh[i]=sh[(i+1)%60]="金火木水土"[j//3]
print("three algorithms",sum(native(i)==N[i] for i in range(60)),sum(pair(i)==N[i] for i in range(60)),sum(sh[i]==N[i] for i in range(60)))
# Shidian raw 丑未数至申 is undefined, not a stem index; variant 辛 separately tested above.
print("raw undefined",[gz(i) for i in range(60) if i%12 in (1,7)])
print("translation",[k for k in range(60) if all(N[i]==N[(i+k)%60] for i in range(60))])
print("pair generation",[(k0,[gz((k0+8*j)%60) for j in range(15)]) for k0 in (0,30)])
print("law tone",Counter((B[i%12],N[i]) for i in range(60)).most_common(2),len(set((B[i%12],N[i]) for i in range(60))))
for d in range(5):
    print(d,"".join(N[(12*d+h)%60] for h in range(0,12,2)),"".join(N[i] for i in range(d,60,5)),Counter(N[i] for i in range(d,60,5)))
print("hour invert",len(set((h,N[(12*d+h)%60]) for d in range(5) for h in range(12))))
print("day N + hour branch -> hour N counts",Counter(len({N[(12*d+h)%60] for d in range(60) if N[d]==e}) for e in "金火木水土" for h in range(12)))
print("day-hour N equal",sum(N[d]==N[(12*d+h)%60] for d in range(60) for h in range(12)))
E_st="木木火火土土金金水水";E_br="水土木木土火火土金金土水"
for nm,key in [("stem+branch",lambda i:(i%10,i%12)),("stem element+branch element",lambda i:(E_st[i%10],E_br[i%12])),("three elements",lambda i:(E_st[i%10],E_br[i%12],N[i])),("stem+branch tone",lambda i:(i%10,i%12,N[i])),("stem+tone",lambda i:(i%10,N[i])),("branch+tone",lambda i:(i%12,N[i])),("name30+branch",lambda i:(i//2,i%12))]:
    c=Counter(key(i) for i in range(60));print(nm,len(c),dict(sorted(Counter(c.values()).items())),max(c.values()))
print("names pair vs actual element offsets",[(gz(i),gz(i+30),ref[i//2],ref[(i+30)//2]) for i in range(0,30,2)])
def san(z):return {0:"仲",1:"季",2:"孟"}[z%3]
print("five-day start",[(gz(i),san(i%12),N[i]) for i in range(0,60,5)])
print("Shen chain",[(gz((8*j)%60),san((8*j)%12),N[(8*j)%60]) for j in range(15)])
print("block sequence","".join(san(i%12) for i in range(0,60,5)))
print("block class+N",Counter((san((i-i%5)%12),N[i]) for i in range(60)))
print("day j%5 + three yuan + N cardinality",len(set((i%5,san((i-i%5)%12),N[i]) for i in range(60))))
print("block class + phase fibers",Counter(Counter((san((i-i%5)%12),i%5) for i in range(60)).values()))
print("all y/d combinations element agreement",sum(N[y]==N[d] for y in range(60) for d in range(60)))
lu=[2,3,5,6,5,6,8,9,11,0]
for name,key in [("禄位+支",lambda i:(lu[i%10],i%12)),("禄位+支+纳音",lambda i:(lu[i%10],i%12,N[i]))]:
    c=Counter(key(i) for i in range(60));print(name,len(c),Counter(c.values()))
# Formal encoding comparison only. Not historical empirical natal samples or physical frequencies.
