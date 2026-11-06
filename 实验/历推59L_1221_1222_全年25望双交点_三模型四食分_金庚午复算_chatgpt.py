#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推59L：1221—1222年金/庚午全年望日、双交点食型、里差跨季节验证。
仅1220-06-17作为一次儒略日名JDN锚；不能称完全独立绝对纪年或遮蔽盲测。
原典: 金史卷21/22、元史卷56/57；现代物理对照 EclipseWise 1201—1300。
从原两表全局朓朒最大值先筛25个望日，再对4个候选使用已核行表内插。
依赖: Python标准库 fractions.Fraction；无星历/联网/拟合参数。
"""
from fractions import Fraction as Q
DAY,YEAR,LUNATION=5230,1910224,154445
SOLARTERM=Q(YEAR,24)
LI=Q(20000*4359,100000)  # 《西游录》几二万里，非实测经度
MODELS={
 "金旧京":(88639696,Q("144110.6066"),Q("142319.9368")),
 "庚午":(20275270,Q("144110.60206"),Q("142319.93062"))
}
# 序号0冬至、12夏至。仅出现候选的节气行需要具体率，其余用历史全表上界排除。
# (气名,初日率,日差,该气初朓朒积绝对值,气内积增加+1/减少-1)
SOLAR={
 8:("谷雨","7.3359",".2159",828,-1),
 9:("立夏","10.7136",".2029",693,-1),
 12:("夏至","19.4864",".1900",0,1),
 20:("霜降","7.2559",".2159",828,-1),
 21:("立冬","10.7136",".2029",693,-1)
}
# (第n日朓朒积,日损益率,朓-1/朒+1)；两史相应原行同值
LUNAR={8:(2148,-63,-1),12:(1311,-427,-1),
       18:(1479,309,1),20:(2007,117,1),24:(1870,-278,1)}
# 由全部金/元24气、28日原表得到的太阳|朓朒|≤940、月亮|朓朒|≤2148。
BOUND=Q(5100)+Q(940)+Q(2148)*Q(10,127)
ANCHOR_JDN=2166831 # 儒略历1220-06-17，唯一外部日期锚

def julian_from_jdn(j):
    a=j+32082;b=(4*a+3)//1461;c=a-(1461*b)//4;d=(5*c+2)//153
    return b-4800+d//10,d+3-12*(d//10),c-(153*d+2)//5+1

def nearest_node(x,period):
    return min(x,period-x,abs(x-period/2))

def sun_correction(integral,ep_year,override=None):
    relative=(integral-ep_year*YEAR)%YEAR
    qi=int(relative//SOLARTERM)
    if qi not in SOLAR:raise ValueError("缺太阳原表节气"+str(qi))
    title,initial,delta,base,trend=SOLAR[qi]
    initial=Q(initial);delta=Q(delta) if override is None else Q(override)
    within=relative-qi*SOLARTERM
    days=int(within//DAY);frac=(within%DAY)/DAY
    slope=(-1 if trend==1 else 1)
    accum=Q(base)+trend*(days*initial+slope*delta*days*(days-1)/2+
                         frac*(initial+slope*delta*days))
    assert 0<=accum<=940,(title,accum)
    # 冬至至夏至前朒加；夏至至冬至前朓减。
    return (accum if qi<12 else -accum),title

def lunar_correction(integral,turn):
    phase=integral%turn
    day=int(phase//DAY)+1
    if day not in LUNAR:raise ValueError("缺月行原表日"+str(day))
    base,rate,sign=LUNAR[day]
    return sign*(Q(base)+rate*((phase%DAY)/DAY)),day

def full_moons(model):
    epoch,_,_=MODELS[model]
    root=epoch*YEAR
    anchor=root-root%LUNATION+26*Q(LUNATION,4)
    seen={}
    for yr in (1220,1221,1222,1223):
        T=(epoch+yr-1220)*YEAR; initial=T-T%LUNATION
        for k in range(14):
            m=initial+(4*k+2)*Q(LUNATION,4)
            day=ANCHOR_JDN+m//DAY-anchor//DAY
            calendar=julian_from_jdn(day)
            if calendar[0] in (1221,1222):seen[m]=calendar
    result=sorted(seen.items())
    assert len(result)==25
    return result,anchor

def scan(model,li=0,autumn_delta=None):
    epoch,turn,node=MODELS[model]
    L=Q(li)*Q(4359,100000)
    events,anchor=full_moons(model)
    results=[]
    for m,date in events:
        raw=m%node
        # 三角不等式：未修正相位距最近交点大于5100+最大可能修正，必不食
        if nearest_node(raw,node)>BOUND:continue
        year_ep=epoch+date[0]-1220
        term=int(((m-year_ep*YEAR)%YEAR)//SOLARTERM)
        S,title=sun_correction(m,year_ep,autumn_delta if term==20 else None)
        A,row=lunar_correction(m+L,turn)
        E=(raw+L/18+S+A*Q(10,127))%node
        D=nearest_node(E,node)
        M=(Q(5100)-D)/340
        typ="不食" if M<=0 else ("全食" if M>=10 else "偏食")
        # 定望日期为古平均望日加太阳/月亮两朓朒和地方里差的日进位。
        true=m+L+S+A
        true_date=julian_from_jdn(ANCHOR_JDN+true//DAY-anchor//DAY)
        results.append(dict(mean_date=date,date=true_date,term=title,
                            lunar_day=row,mag=M,kind=typ,raw=raw,dist=D))
    return events,results

def main():
    dates=[(1221,5,8),(1221,11,1),(1222,4,27),(1222,10,22)]
    types=["偏食","偏食","全食","全食"]
    groups={}
    for name,model,li in (("金旧京","金旧京",0),("庚午寻思干","庚午",0),
                          ("庚午东向两万里","庚午",20000)):
        allmonths,events=scan(model,li)
        assert len(allmonths)==25 and len(events)==4
        assert [r["date"] for r in events]==dates,(name,events)
        assert [r["kind"] for r in events]==types
        groups[name]=events
        print("\n"+name+": 全年25望日→四个候选:")
        for r in events:
            print(" 平望",r["mean_date"],"定望",r["date"],
                  "节气",r["term"],"月行日",r["lunar_day"],
                  "食分",round(float(r["mag"]),6),r["kind"])
    # 不是四个独立物理观测，而是四季不同相位的历史算法间互证。
    for old,new in zip(groups["金旧京"],groups["庚午东向两万里"]):
        assert abs(old["mag"]-new["mag"])<Q(".007")
    for r,x in zip(groups["庚午寻思干"],
                   ("2.833119","4.462295","12.316917","13.560250")):
        assert abs(r["mag"]-Q(x))<Q(".000001")
    # 已有1220年单事件原公式回归，不以其食分作为参数求解目标。
    epoch,turn,node=MODELS["庚午"]
    T=epoch*YEAR; e=T-T%LUNATION+26*Q(LUNATION,4)
    S,title=sun_correction(e,epoch);A,row=lunar_correction(e,turn)
    assert title=="夏至" and row==18
    assert abs(float(S+Q("52.95916428298279")))<1e-8
    assert abs(float(A-Q("1552.1410018967495")))<1e-8
    m=(Q(5100)-nearest_node((e%node+S+A*Q(10,127))%node,node))/340
    assert abs(float(m-Q("2.1643109922411146")))<1e-9
    # 霜降日差可能分位/异文: 改它不能改变这4次分类。
    for diff in (".18",".2159",".25"):
        _,events=scan("庚午",autumn_delta=diff)
        assert [r["kind"] for r in events]==types
    # 古食分M>0与现代NASA 1221-05-08本影mag<0，仅比较进入本影的分类。
    assert groups["庚午寻思干"][0]["mag"]>0 and Q("-.0329")<0
    print("\nPASS 两年全年25望、双交点上界、四次食型及金庚午跨季节关系。")
    print("HOLD 古刻舍位/地理时制/食分物理意义；现代标签早已知晓，非严格盲测。")

if __name__=="__main__":
    main()
