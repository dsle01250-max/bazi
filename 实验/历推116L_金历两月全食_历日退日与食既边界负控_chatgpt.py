#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推116L 1182-06/1183-06金大明历月全食留出；1182-12回归。
仅从《金史》21/22电子传本冻结输入；现代EclipseWise数据仅在输出后比较。
不将1182年6月白昼汎余代入《金史》夜间月食时差模块。
"""
from fractions import Fraction as Q

D=Q(5230); Y=Q(1910224); L=Q(154445); BASE=88639656
TURN=Q(1441106066,10000); NODE=Q(1423199368,10000)
LONG=Q(116*60+20,60)  # 中都条件代理，不证明古代食甚钟时参考子午圈
# 节气：(名称, 朓/朒, 初积, 初率, 日差, 每日加/减)
SOLAR={
    11:("芒种","朒",Q(276),Q("16.7852"),Q("0.19"),-1),
    12:("夏至","朓",Q(0),Q("19.4864"),Q("-0.19"),1),
    23:("大雪","朓",Q(276),Q("16.7852"),Q("0.19"),-1)
}
# 月转：(朓/朒, 初积, 损益率, 转定分)
MOON={
    10:("朓",Q(1921),Q(-258),Q(1271)),
    22:("朒",Q(2140),Q(-86),Q(1359)),
    26:("朒",Q(1224),Q(-438),Q(1449))
}
# 对照EclipseWise 同一星历族UT1，输入仅用于程序末端验算
UT1={
    (1182,6,18):[(3,16,"58.4"),(4,23,"49.2"),(4,56,"21.1"),(5,28,"54.0"),(6,35,"45.2")],
    (1183,6,7):[(18,7,"36.9"),(19,21,"34.3"),(19,48,"57.8"),(20,16,"24.0"),(21,30,"22.3")],
    (1182,12,11):[(19,37,"34.5"),(20,41,"13.8"),(21,32,"29.7"),(22,23,"44.7"),(23,27,"23.2")]
}
def jdn(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083
def julian(j):
    c=j+32082; d=(4*c+3)//1461; e=c-(1461*d)//4
    m=(5*e+2)//153
    return (d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1)
def sex(j):
    i=(24+j-jdn(1181,12,23))%60
    return "甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12]
def sec(z):
    h,m,s=z
    return Q(h*3600+m*60)+Q(s)
def clk(u):
    s=float(u*86400/D)
    return f"{int(s//3600)%24:02d}:{int(s%3600//60):02d}:{s%60:06.3f}"
t_a=(BASE+1)*Y; m_a=t_a-t_a%L; w_a=m_a+13*L+L/2
assert w_a%D==Q(2045,2)  # 105L冻结干支锚，不从留出NASA反标定
offset=jdn(1181,12,23)-int(w_a//D)
def oldj(z): return int(z//D)+offset

def old_event(year, month, day, n):
    t=(BASE+year-1180)*Y; m0=t-t%L; z=m0+n*L+L/2
    assert abs(oldj(z)-jdn(year,month,day))<=1
    q=int((z-t)//(Y/24))%24
    sn,stype,s0,rate,delta,sgn=SOLAR[q]
    age=(z-t)%(Y/24); whole=int(age//D); rem=age%D
    sun=s0+sgn*(sum((rate+i*delta for i in range(whole)),Q(0))+
                    (rate+whole*delta)*rem/D)
    ld=int((z%TURN)//D)+1; mx=z%TURN%D
    mtype,m0,mdelta,v=MOON[ld]
    moon=m0+mdelta*mx/D
    a=-sun if stype=="朓" else sun
    b=-moon if mtype=="朓" else moon
    net=a+b
    fixed=z+net
    ingres=(z%NODE+a+Q(10,127)*b)%NODE
    dist=min(ingres,abs(ingres-NODE/2),NODE-ingres)
    full=dist<=1700
    I=(Q(1700)-dist)/340
    mag=(Q(5100)-dist)/340
    raw=z%D+Q(1337)*net/v
    fan=raw%D
    night=(q in (11,23) and fan<D/4)
    # 金史月食卯前：只在原文夜间定义域加二次时差；夏至白昼不可照搬
    peak=fan+4*fan*fan/Q(100000) if night else None
    return locals()

def run():
    for case in [(1182,6,18,6),(1183,6,7,6),(1182,12,11,12)]:
        y,m,d,n=case; x=old_event(*case)
        s=list(map(sec,UT1[(y,m,d)]))
        modern_U=(s[4]-s[0])/60
        modern_K=(s[3]-s[1])/60
        oldd=x["dist"]; I=x["I"]; v=x["v"]
        print(f"\n{y}-{m:02}-{d:02} n={n} 气{x['sn']} 月转日{x['ld']} v={v}")
        print("sun,moon,net",float(x["sun"]),float(x["moon"]),float(x["net"]))
        print("dist,I,M",float(oldd),float(I),float(x["mag"]),
              "ancient total?",x["full"],"modern total: yes")
        print("望定余",float(x["fixed"]%D),"raw_fan",float(x["raw"]),
              "peak",clk(x["peak"]) if x["peak"] is not None else "DAYTIME_RULE_UNSUPPORTED")
        print("modern U_total,K_total",float(modern_U),float(modern_K))
        strategies=(("10+I",10+I),("10",Q(10))) if x["full"] else (("partial",x["mag"]),)
        out={}
        for label,M in strategies:
            for C in (30,35):
                U=M*(C-M)*2100/v
                Umin=U*2880/D
                out[label,C]=Umin
                print("U_total",label,C,float(Umin),"error",float(Umin-modern_U))
        if x["full"]:
            K=I*(15-I)*4200/v
            Kmin=K*2880/D
            upper=Q(50)*Q(4200)*2880/(v*D)  # I<=5, max I*(15-I)=50
            print("K_total",float(Kmin),"error",float(Kmin-modern_K),
                  "universal_upper",float(upper))
        else:
            print("K_total NOT_DEFINED_BY_ANCIENT_RULE: no 食既/生光 contacts")
        if (y,m,d)==(1182,6,18):
            assert (x["q"],x["ld"],v)==(12,26,1449)
            assert Q(1612)<oldd<Q(1614) and x["full"]
            assert Q(6)<Kmin<Q(7)
            assert x["peak"] is None  # event is daylight at Zhongdu
            assert abs(out["10",35]-modern_U)<Q(1)
        elif (y,m,d)==(1183,6,7):
            assert (x["q"],x["ld"],v)==(11,22,1359)
            assert Q(1859)<oldd<Q(1860) and not x["full"]
            assert x["fixed"]%D<Q("1047.07") # Jin sunrise near 芒种/夏至, no interpolation needed
            nominal=oldj(x["fixed"])-1
            assert julian(nominal)==(1183,6,7) and sex(nominal)=="己卯"
            assert abs(out["partial",35]-modern_U)<Q(4)
            assert x["peak"] is not None
            modern_LMT=(s[2]+LONG*240)%86400
            print("night peak ancient",clk(x["peak"]),
                  "modern condition LMT",float(modern_LMT),
                  "error minutes",float((x["peak"]*86400/D-modern_LMT)/60))
            print("1183 historical record 金史20 五月己卯月食既, old model says only partial")
        else:
            assert (x["q"],x["ld"],v)==(23,10,1271)
            assert abs(I-Q("4.2978772153"))<Q(1,10**7)
            nominal=oldj(x["fixed"])-1
            assert julian(nominal)==(1182,12,11) and sex(nominal)=="辛巳"
            assert x["fixed"]%D<Q(1557)
            assert abs(x["peak"]-Q("1136.5262477939"))<Q(1,10**6)
            assert upper<modern_K  # d>=0 cannot match modern central total duration
            print("1182Dec original positive control: calendar 辛巳 and historical '月食既'")
    print("\nPASS: 116L 2 held-outs + 115L frozen control. Historical version not determined.")
if __name__=="__main__":run()
