"""GFTA 通用记录检索与原例核对，Python 3.9+，只读，标准库。"""
import argparse
import json
import re
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "研究整理"
DATA = json.loads((ROOT / "GFTA_技术图谱_chatgpt.json").read_text(encoding="utf-8"))
NORMS = (ROOT / DATA["功能字典"]).read_text(encoding="utf-8")
T = {t["编号"]: t for t in DATA["技术"]}
F = dict(re.findall(r"^\| (F\d\d) \| ([^|]+?) \|", NORMS, re.M))
B = DATA["核对资料"]


def check(test, problem):
    if not test:
        raise ValueError(problem)


def validate():
    check(set(F) == {f"F{n:02}" for n in range(1,13)}, "功能字典不完整")
    check(len(T) == len(DATA["技术"]), "编号重复")
    fields = DATA["字段"]
    check(len(set(fields)) == len(fields) == 13, "字段不全")
    for key, r in T.items():
        check(r["名称"] and r["WHAT"] and r["WHY"], key)
        check(set(r["HOW"]) == set(fields) and all(v.strip() for v in r["HOW"].values()), key)
        check(r["功能"] and set(r["功能"]) <= set(F), key + " 功能")
        check(r["出处"] and set(r["出处"]) <= set(DATA["来源索引"]), key + " 来源")
    for e in DATA["连接"]:
        for p in ("上游","下游"):
            k, f = e[p].split(":")
            check(k in T and f in T[k]["功能"], e)
        check(e["关系"] in ("调用","依赖","转换","继承","综合"), e)
        check(e["依据"] in ("算例","规则","候选") and e["限定"] and e["传递"], e)
    for c in DATA["比较"]:
        check(set(c["对象"]) <= set(T) and all(c[k] for k in
              ("功能相似","机制相似","数学同构","历史同源","区分问题")), c)
    return {"记录":len(T),"字段":len(T)*13,"功能数":len(F),"关系":len(DATA["连接"]),
            "候选关系":sum(e["依据"]=="候选" for e in DATA["连接"]),"已登记比较":len(DATA["比较"])}


def segment(row, x):
    stop = 0
    for who, size in row:
        stop += size
        if 0 <= x < stop:
            return who
    raise ValueError("超出区间")


def place(d, z, x):
    """z 从 1 起。x 为区内角度，按左闭右开复算。返回落区，未包含评分。"""
    check(1 <= z <= 12 and 0 <= x < 30, "位置范围")
    part = Q(x) * d // 30
    odd, m, g = z % 2, (z-1) % 3, (z-1) % 4
    if d == 2:
        return 5 if odd != part else 4
    if d == 30:
        i = segment(B["T13"][::1 if odd else -1], x)
        return ([1,11,9,3,7] if odd else [8,10,12,6,2])[i-1]
    if d in (1,3,4,12,60):
        start, step = z, {3:4,4:3}.get(d,1)
    else:
        start = {7:z if odd else z+6, 9:(1,10,7,4)[g], 10:z if odd else z+8,
                 16:(1,5,9)[m], 20:(1,9,5)[m], 24:5 if odd else 4,
                 27:(1,4,7,10)[g],40:1 if odd else 7,45:(1,5,9)[m]}[d]
        step = 1
    return (start-1+step*part)%12+1


def appointments():
    """限定到原例的核对。输入为教材记录，分数用六十进制整数比较。"""
    examples = []
    def as_units(triple):
        n, m, s = triple
        check(0 <= m < 60 and 0 <= s < 60, triple)
        return 3600*n + 60*m + s

    for chart in B["选任示例"]:
        rows = chart["数据"]
        check(sum(r[2] for r in rows) == 5 and len(rows) == 3, chart)
        def decide(contact, special):
            pool = [r for r in rows if (r[4] or not contact) and not (r[5] and special)]
            check(bool(pool), "两例外的替补规则需另查")
            peak = max(as_units(r[3]) for r in pool)
            return [r[0] for r in pool if as_units(r[3]) == peak]
        alt = [decide(a,b) for a,b in ((False,False),(True,False),(False,True),(True,True))]
        check(alt[-1] == [chart["任职"]], chart)
        examples.append([e[0] for e in alt if len(e)==1])
    check(examples == [list("ABAB"), list("AABC")], "例盘的两项条件")
    start, a, b = B["任期"]
    remainder = divmod(30*60-60*start[0]-start[1],60)
    hours, mm = divmod(60*(a[1]+b[1])+a[2]+b[2],60)
    dd, hh = divmod(hours,24)
    duration = (a[0]+b[0]+dd,hh,mm)
    check(remainder == (23,23) and duration == (284,16,28), "原表两行合计")

    v = B["取主管"]
    owner = lambda z: B["十二落区主管"][z-1]
    lords = [owner((z+8)%12+1) for z in v["起点区"]]
    check(lords == [2,2,5], "三路原主管")
    rank = v["强弱从高到低"].index
    def compare(replace=None):
        pos = {int(k):tuple(row) for k,row in v["原主管位置"].items()}
        if replace is not None:
            pos[5] = (pos[5][0],replace)
        def transform(p):
            return owner(place(9,*pos[p]))
        after = [transform(p) for p in lords]
        pick_first = transform(min(lords,key=rank))
        pick_last = min(after,key=rank)
        return [after,pick_first,pick_last]
    original, changed = compare(),compare(v["改值"])
    check(original == [[3,3,6],6,6] and changed == [[3,3,7],7,3], "比较与重定位")
    changes = {d:[place(d,1,x) for x in (14,11)] for d in (2,3,9,30)}
    check([k for k,(a,b) in changes.items() if a!=b] == [9],"四项局部对照")
    return {"年度两例":examples,"剩余度分":remainder,"原表前段天时分":duration,"先比或后比":[original,changed],"变换对照":changes}


def two_way():
    """两条竞争查法。固定六组成员再换位置，另列宽域。均不判实历。"""
    from itertools import combinations
    source = B["双向核对"]
    people = "ABCDEFGHIJ"
    needed = dict(zip(people,source["所需"]))
    fixed = dict(zip(people,source["指定位置"]))
    inside = B["月份清单"]
    universe = [people[i%10]+str(1+(i+10)%12) for i in range(60)]
    check(len(set(universe))==60 and len(set(needed.values()))==10, "输入种数")
    check(all(k in inside[z-1] for k,z in fixed.items()), "专位必须在名单内")
    def flags(left,right):
        a, b = needed[left[0]], needed[right[0]]
        x, y = int(left[1:]), int(right[1:])
        return a in inside[y-1] and b in inside[x-1], fixed[a]==y and fixed[b]==x
    def kinds(pair):
        return "".join(sorted(t[0] for t in pair))
    ref = source["卷604"]
    old = ref[:3] + [source["卷五第四对"]] + ref[4:]
    for table, expected in ((ref,6),(old,5)):
        check(all(x in universe for row in table for x in row), "例组越界")
        check([sum(col) for col in zip(*(flags(*row) for row in table))] == [expected]*2, table)
    by_group = {kinds(pair):[] for pair in ref}
    check(len(by_group)==6, "六对成员")
    counts = [0,0,0,0]
    fixed_counts = [0,0,0,0]
    no_four = [0,0,0,0]
    hits = []
    def quarters(pair):
        return {int(z[1:]) for z in pair} & set(source["四个位置"])
    for pair in combinations(universe,2):
        a,b = flags(*pair)
        which = a + 2*b
        counts[which] += 1
        if not quarters(pair):
            no_four[which] += 1
        if which==1:
            hits.append(pair)
        k = kinds(pair)
        if k in by_group:
            fixed_counts[which] += 1
            if which==1:
                by_group[k].append(sorted(pair))
    check(counts==[1675,85,0,10] and fixed_counts==[206,4,0,6], "无序异柱对照")
    check(flags("A7","B12")== (True,False) and flags("A7","B8")== (True,True), "只换一位")
    check(no_four==[755,15,0,10],"去掉四个位置")
    extras = [p for g in by_group.values() for p in g]
    check(all(len(quarters(p))==1 for p in extras)
          and sorted(next(iter(quarters(p))) for p in extras)==source["四个位置"], "四组差异")
    # 另一个域，日与时有序，允许两端相同。表五从子起，内部位置编号从寅起。
    hcounts = [0,0,0,0]
    formal, contrast = [], []
    for day in universe:
        first = people.index(source["子时起干"][people.index(day[0])])
        for t in range(12):
            hour = people[(first+t)%10]+str(1+(t+10)%12)
            check(hour in universe, hour)
            a,b = flags(day,hour)
            hcounts[a+2*b] += 1
            if b:
                formal.append([day,hour])
            if a and not b and not quarters((day,hour)):
                contrast.append([day,hour])
    check(hcounts==[679,34,0,7] and len(contrast)==6, "日时对")
    diff = {frozenset(p) for p in formal} - {frozenset(p) for p in ref}
    check(len(formal)==7 and diff=={frozenset(("H4","J4"))}
          and ["D2","E7"] in contrast, "原书例在限定域中的位置")
    check(len(hits)==85, "保留差例")
    return {"统计列":["均否","仅名单","仅指定位置","均是"],"全体不同两柱":counts,
            "去掉四处":no_four, "日时有序":hcounts,"按日配时两法都中":formal,
            "按日配时排四处仅名单":contrast,"全域仅名单明细":hits,
            "固定六对成员":fixed_counts,"仅名单命中":by_group}


def replacements():
    """只考察经他人接替的入口，不尝试生成天文图。"""
    dataset = B["替补试验"]
    total, roles, original = (dataset[k] for k in ("人数","原职数","唯一联系者"))
    check((total,roles,original) == (7,5,0), "替补域")
    rows = []
    for k in range(1,roles+1):
        nominated = set(range(k))
        counts = [0]*4
        n = 0
        for contact_mask in range(1 << (total-k)):
            direct = {original} | {i for i in range(k,total) if contact_mask >> (i-k) & 1}
            for mask in range(1 << (total-1)):
                partners = {i for i in range(1,total) if mask >> (i-1) & 1}
                sets = [partners, partners & nominated, partners & direct, partners & nominated & direct]
                check(not sets[3] and sets[2].isdisjoint(nominated), "唯一性")
                counts = [x + int(bool(y)) for x,y in zip(counts,sets)]
                n += 1
        check(n == 64*2**(7-k), "遍历")
        check(counts == [n-n//64, n-n//2**(k-1), n-2**(k-1)*3**(7-k), 0], "集合计数")
        rows.append([k,n,*counts])
    check(rows[-1] == [5,256,252,240,112,0], "五人各一职")
    return {"列":["不同人","试验数","只查原人","再限名单","再查起点","两项都加"],
            "分组":rows,"共计":sum(row[1] for row in rows)}


def transmission():
    """可传递信息的充分性，以相对步数和表中列名为准。"""
    from itertools import combinations
    tab = B["递推对读"]
    own = tab["逐区主管"]
    check(len(own)==12 and own==B["十二落区主管"], "十二主管表对读")
    pairs = [(x,y) for x,y in combinations(range(12),2) if own[x]==own[y]]
    check(len(pairs)==5, "同主管位置对")
    same = [[s for s in range(12) if own[(x+s)%12]==own[(y+s)%12]] for x,y in pairs]
    check(same==[[0,6]]*4+[[0]], "同起点主管的平移")
    distinguish = {tuple(own[(a+s)%12] for s in (0,1)) for a in range(12)}
    check(len(distinguish)==12, "相邻两项唯一识别起点")
    twice = sum(own[(x+s+t)%12]==own[(y+s+t)%12]
                for x,y in pairs for s in range(12) for t in range(12))
    check(twice==108, "两级位移")
    alphabet = "ABCDEFGHIJ"
    month, hour = (tab[k] * 2 for k in ("年起月","日起时"))
    for i in range(10):
        for x, start in ((month,2),(hour,0)):
            check(x[i]==x[(i+5)%10], "成对标记")
            check(x[i]==''.join(alphabet[(2*i+start+j)%10] for j in range(12)), "逐格还原")
    check(len(set(month))==len(set(hour))==5, "等价类")
    # b=0 指两张表中名称相同的第一位置，月表该列排第十一。
    positions = [[month[i][(b-2)%12] == hour[i][b] for b in range(12)] for i in range(10)]
    check(positions==[[False]*2+[True]*10]*10, "同名列")
    check(all(month[i][(b-2)%12] == hour[(i+int(b<2))%10][b]
              for i in range(10) for b in range(12)), "跨界校正")
    check(all((alphabet.index(month[i][j])-alphabet.index(hour[i][j]))%10==2
              for i in range(10) for j in range(12)), "同列序差")
    return {"同主管位置对":[[x+1,y+1] for x,y in pairs], "每对同值步数":same,
            "当前及下一位组合种数":len(distinguish),"一层同值":sum(map(len,same)),
            "两层同值":twice,"各表等价类":[len(set(month)),len(set(hour))],
            "两表同名同值":sum(sum(row) for row in positions),"跨界校正后同值":120}


def three_stages():
    """三条条件例逐条还原，另在同一严格序下测试三种选择顺序。"""
    from itertools import permutations
    own = B["十二落区主管"]
    starts, first, dest, second = [0,6,7], [], [], []
    for p,z,a in B["新九分条件例"]:
        first.append(own[(p-1+9)%12])
        dest.append(place(9,z,a))
        second.append(own[dest[-1]-1])
    check((first,dest,second)==([5,6,3],[8,11,2],[1,2,5]), "三条九分路径")
    people = set(starts+first+second)
    check(len(people)==7, "合并重复身份")
    counts = [0,0,0]
    witness = None
    for order in permutations(sorted(people)):
        # 仅用于区分程序，强弱表不从角度反推。
        winners = [second[min(range(3), key=lambda i: order.index(stage[i]))]
                   for stage in (starts, first, second)]
        amount = len(set(winners))
        counts[amount-1] += 1
        if amount==3 and witness is None:
            witness = [list(order),winners]
    check(counts==[656,3408,976], "三路可分")
    return {"比较起点":starts,"原主管":first,"新位置":dest,"新主管":second,
            "得到一二三种结果":counts,"三异示例":witness}


def symmetry():
    """比较十二种编号反射。边界按原像与像的全部切点细分，取开段内部。"""
    from itertools import permutations
    own = B["十二落区主管"]
    def flip(z, c=9):
        return (c-z-1)%12+1
    def cuts(d,z):
        if d==30:
            splits = (5,10,18,25) if z%2 else (5,12,20,25)
            return set(map(Q,(0,*splits,30)))
        return {Q(30*i,d) for i in range(d+1)}
    def samples(d,c):
        for z in range(1,13):
            other = flip(z,c)
            edges = sorted(cuts(d,z) | {30-x for x in cuts(d,other)})
            for a,b in zip(edges,edges[1:]):
                mid = (a+b)/2
                yield place(d,z,mid),place(d,other,30-mid)
    result = []
    for d in B["项序"]:
        rows = list(samples(d,9))
        inv = [c for c in range(12) if all(y==flip(q,c) for q,y in samples(d,c))]
        result.append([d,len(rows),sum(y==flip(q) for q,y in rows),
                       sum(y==q for q,y in rows),
                       sum(own[y-1]==own[q-1] for q,y in rows),inv])
    check([d for d,n,r,_,_,_ in result if n==r]==[1,7,16,30], "同一反射")
    check([d for d,n,_,_,a,_ in result if n==a]==[2,30], "同主管全覆盖")
    check(result[12]==[30,60,60,0,60,[9]], "五段法的唯一编号反射")
    bounds = {}
    for key in ("T13","T19","T22"):
        # 三张表的切点均在整度。除切点外，每个1度开段上主管恒定。
        def manager(z,x):
            if key=="T13":
                return segment(B[key][::1 if z%2 else -1],x)
            return segment(B[key][z-1],x)
        grid = [[manager(z,Q(2*j+1,2)) for j in range(30)] for z in range(1,13)]
        bounds[key] = [sum(grid[z-1][j]==grid[flip(z,c)-1][29-j]
                       for z in range(1,13) for j in range(30)) for c in range(12)]
        check(bounds[key][9]==max(bounds[key]),key)
    check([bounds[k][9] for k in ("T13","T19","T22")]==[360,88,76], "同主角宽")
    check([c for c,n in enumerate(bounds["T13"]) if n==360]==list(range(1,12,2)), "奇偶")
    retained = sum(own[place(30,z,x)-1]==own[place(30,flip(z),30-x)-1]
                   for z in range(1,13) for x in sorted(cuts(30,z)-{0,30}))
    check(retained==0, "内切点按双侧左闭右开时单查")
    # 把每个管理者、宽度、两个对应位置一起重新排序，另一组同步逆序。
    left = [1,11,9,3,7]
    right = [8,10,12,6,2]  # 按原管理者编号配对，使用时反序
    variants = 0
    for order in permutations(range(5)):
        a = [left[i] for i in order for _ in range(B["T13"][i][1])]
        b = [right[i] for i in reversed(order) for _ in range(B["T13"][i][1])]
        variants += all(flip(x)==y and own[x-1]==own[y-1] for x,y in zip(a,reversed(b)))
    check(variants==120, "逆序不足以确定原次序")
    return {"列":["分项","开段","同一反射","同位置","同主管","通过的位置反射参数"],
            "各项":result,"同主管角宽":bounds,"内切点同主":retained,"可逆排列":variants}


def run():
    report = validate()
    audit = whole_chart()
    report["整盘核查"] = {k: audit[k] for k in ("问题数","路径数","线索数","逐干","按类")}
    order = B["项序"]
    check(order==[1,2,3,4,7,9,10,12,16,20,24,27,30,40,45,60], "项序")
    check(sum(B["十六项上限"])==20 and len(B["十六项上限"])==16, "权重")
    for z in range(1,13):
        for j in range(9):
            x = Q(10*j,3)
            check(place(9,z,x)==(z-1+(0,8,4)[(z-1)%3]+j)%12+1, ("九分",z,j))
        for d in order:
            for k in range(d):
                check(1<=place(d,z,Q(k*30,d))<=12, (z,d,k))
    report["九分两起法相同段数"] = 108
    ex = B["六项算例"]
    a,b,c = ex["区内角度"]
    deg = a + Q(b,60) + Q(c,3600)
    loc = [place(d,ex["原区"],deg) for d in order]
    lord = [B["十二落区主管"][i-1] for i in loc]
    total, partial = Q(0), Q(0)
    for k,pos,owner,cap,val,score in ex["数据"]:
        j = int(k[1:])-1
        check((loc[j],lord[j])==(pos,owner), k + " 位置或主管")
        check(Q(cap*val,20)==Q(str(score)), k + " 分值")
        total += Q(str(score))
        partial += Q(str(B["十六项上限"][j])) * val / 20
    check(total == Q(str(ex["总分"])) and partial == Q("8.45"), "复算")
    report.update({"十六落区":loc, "主管序号":lord,"六项合计":float(total),
                   "仅把原六项换用十六项权重的小计":float(partial)})
    check(len(B["T19"])==len(B["T22"])==12,"表行数")
    same = 0
    for greek, annual in zip(B["T19"],B["T22"]):
        for row in (greek, annual):
            check(sorted(i for i,_ in row)==[1,2,3,4,5] and sum(n for _,n in row)==30,"宽度")
        for (i,w),(j,v) in zip(greek,annual):
            check(w==v, "宽度异文")
            same += i==j
    check(same==56, "主体次序")
    report["两逐区表同位同主"]=same
    names = B["索引"]["成员五类"]
    group = {token:i for i,s in enumerate(names) for token in s}
    exact, differ, unresolved, broad = [],[],[],[]
    check(len(B["月份清单"])==len(B["分日表"])==12, "月份")
    for n,(members,periods) in enumerate(zip(B["月份清单"],B["分日表"]),1):
        check(sum(d for _,d in periods)==30, "名义分日")
        items = {name for name,_ in periods}
        if {group[v] for v in members}=={group[v] for v in items}:
            broad.append(n)
        if items & set("XYZ"):
            # 不认定土项究竟是哪一个干。即使补成任一土干，能否相等？
            if not any(set(members)==(items-set("XYZ"))|{x} for x in "EF"):
                differ.append(n)
            else:
                unresolved.append(n)
        elif set(members)==items:
            exact.append(n)
        else:
            differ.append(n)
    check(exact==[4] and unresolved==[1,7] and len(differ)==9 and len(broad)==10,"成员/大类")
    report["逐月"] = {"精确相合":exact,"有别":differ,"待核":unresolved,"只按大类相合":broad}
    def snapshot(x):
        return [place(d,1,Q(x)) for d in (2,3,9,30)]
    checks=[]
    for p,q,expect in [("14.5","15.5",[2]),("17.5","18.5",[30]),("13.25","13.5",[9]),("19.5","20.5",[3,9])]:
        left,right = snapshot(p),snapshot(q)
        changed=[d for d,i,j in zip((2,3,9,30),left,right) if i!=j]
        check(changed==expect,(p,q,changed))
        checks.append([p,q,left,right,changed])
    report["固定原区改角度"]=checks
    # 下面两组比较检验主管与落区是否分离。
    owner=lambda z,x:B["十二落区主管"][place(30,z,Q(x))-1]
    check(owner(1,14)==owner(2,14)==3 and place(30,1,14)!=place(30,2,14), "同主异区")
    check(segment(B["T19"][2],11)==3 and segment(B["T22"][2],11)==5, "第三类分歧")
    check(10 < 11 <= 12, "用途分界")
    report["任职"] = appointments()
    report["双向"] = two_way()
    report["替补"] = replacements()
    report["层级"] = transmission()
    report["分三层比较"] = three_stages()
    report["镜像"] = symmetry()
    return report



def check_blind():
    """只在主动进行遮名试验时提示原名，不改变正式条目的证据等级。"""
    p = re.compile(r"\bD\d+|八字|人元司令|藏干|天干|地支|天乙|星座|三分性|塔吉卡|五行|Varga|Hora|Haddā|Triṃśāṃśa", re.I)
    hits = {}
    for key, r in T.items():
        words = set(p.findall(" ".join([r["WHAT"], *r["HOW"].values(), r["WHY"]])))
        if words:
            hits[key] = sorted(words)
    return hits


def whole_chart(names=False):
    """R5 按用途索引本方用例。分路是研究问题，不建立跨书的调用边。"""
    view = DATA["整盘研究"]
    cited = set()
    routes = 0
    def register(line, size):
        check(len(line) == size and all(x.strip() for x in line), line)
        ids = line[-1].split()
        check(set(ids) <= set(T), line)
        cited.update(ids)
    for task in view["问题"]:
        check(all(task[q] for q in ("题", "问题", "路径", "共同", "改写", "检验", "保留")), task)
        for line in task["路径"]:
            register(line, 5)
            routes += 1
    for line in view["线索"]:
        register(line, 4)
    check(view["规范"] == "R5" and "项目研究规范 R5" in NORMS, "规范版本")
    check(len({q["题"] for q in view["问题"]}) == len(view["问题"]), "重复问题")
    check(len({q[0] for q in view["线索"]}) == len(view["线索"]), "重复线索")
    # 比较当日所需成员能否由一张固定名单筛出，不断言两书共用同一表。
    group = {c: i for i, row in enumerate(B["索引"]["成员五类"]) for c in row}
    branches = "寅卯辰巳午未申酉戌亥子丑"
    check(len(B["月份清单"]) == len(B["分日表"]) == len(branches), "十二月")
    monthly, outside, coarse = {}, [], []
    for z, members, spans in zip(branches, B["月份清单"], B["分日表"]):
        days = [v for v, width in spans for _ in range(width)]
        check(len(days) == 30 and set(members) <= set("ABCDEFGHIJ"), z)
        status = [2 if v in "XYZ" else int(v not in members) for v in days]
        missing = [group[v] not in {group[c] for c in members} for v in days]
        outside.extend([z for i in status if i == 1])
        coarse.extend([z for miss in missing if miss])
        monthly[z] = dict(名单=members, 分日="".join(days), 逐干=[status.count(i) for i in range(3)],
                           按类=[30-sum(missing), sum(missing)])
    daily = [sum(r["逐干"][i] for r in monthly.values()) for i in range(3)]
    check(monthly["卯"]["名单"] == "B" and monthly["卯"]["分日"] == "A"*7+"B"*23, "卯")
    check(daily == [261, 53, 46] and len(outside) == 53, "逐干包含检验")
    check(coarse == ["亥"]*5 and monthly["亥"]["分日"].startswith("E"*5), "五类包含检验")
    # 对照 T153、T154。三宿组首据颂读，另存英表异读。
    period = B["专题25"]["九位"]
    persons = period["次序"]
    check(len(persons) == len(set(persons)) == 9, "人员数")
    one = {z: who for who, row in zip(persons, period["逐宿表"]) for z in row}
    three = {(z+i-1)%27+1: who for who, z in zip(persons, period["据颂组首"]) for i in range(3)}
    check(set(one) == set(three) == set(range(1,28)), "宿位置")
    check(all(one[i] == persons[(i-3)%9] and three[i] == persons[((i-6)%27)//3]
              for i in one), "不同的进入点和更换步长")
    result = dict(整盘研究=view, 问题数=len(view["问题"]), 路径数=routes, 线索数=len(view["线索"]),
                  逐干顺序=["在列","不在","土项待核"], 逐干=daily, 按类=[360-len(coarse),len(coarse)],
                  月表=monthly, 两种宿序=[[i,one[i],three[i]] for i in range(1,28)])
    if names:
        result["材料"] = {k: [T[k]["名称"], T[k]["出处"]] for k in sorted(cited, key=lambda n:int(n[1:]))}
    return result


def main():
    ap=argparse.ArgumentParser(description="校验、按功能筛选或并排查看通用描述。")
    ap.add_argument("ids",nargs="*",help="技术编号，如 T13 T17 T18 T19")
    ap.add_argument("--function",choices=list(F))
    ap.add_argument("--names",action="store_true",help="显示原名和来源索引")
    ap.add_argument("--edges",action="store_true",help="显示与所选记录相连的关系")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--structure", action="store_true", help="按整盘用途查看路径、待查线索及成员检验")
    mode.add_argument("--blind-check", action="store_true", help="可选的遮名用词提示，不影响研究登记")
    args=ap.parse_args()
    if args.structure or args.blind_check:
        if args.ids or args.function or args.edges:
            ap.error("整盘与遮名模式请单独查询")
        validate()
        print(json.dumps(whole_chart(args.names) if args.structure else check_blind(), ensure_ascii=False))
        return
    if not (args.ids or args.function or args.names or args.edges):
        print(json.dumps(run(),ensure_ascii=False))
        return
    validate()
    if set(args.ids)-set(T):
        ap.error("编号不在图谱中")
    ks=[k for k in args.ids or T if not args.function or args.function in T[k]["功能"]]
    if not ks:
        ap.error("没有匹配的记录")
    fields={"职责":lambda r:r["WHAT"],"功能":lambda r:" ".join(r["功能"])}
    fields.update({k:(lambda r,f=k:r["HOW"][f]) for k in DATA["字段"]})
    fields["用途"]=lambda r:r["WHY"]
    fields["依据"]=lambda r:r["依据"]
    if args.names:
        fields["名称"]=lambda r:r["名称"]
        fields["出处"]=lambda r:" ".join(r["出处"])
    print("字段",*ks,sep="\t")
    for name, fn in fields.items():
        print(name,*(fn(T[k]) for k in ks),sep="\t")
    if args.names:
        for sid in sorted({x for k in ks for x in T[k]["出处"]}):
            print(sid,*DATA["来源索引"][sid],sep="\t")
    if args.edges:
        for e in DATA["连接"]:
            if any(e[n].split(":")[0] in ks for n in ("上游","下游")):
                print(*(e[n] for n in ("上游","下游","关系","传递","依据","限定")),sep="\t")


if __name__=="__main__":
    main()
