#!/usr/bin/env python3
# P300 conditional dated almanac and two textual month-table operators.
from math import gcd
import json
H=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
S=[x for x in H if x!="牛"]
A=list("翼角氐心箕女室娄昴觜鬼星")
ROWS=["虚室奎胃毕参鬼星翼角氐心","危壁娄昴觜井柳张轸亢房尾","室奎胃毕参鬼星翼角氐心箕","壁娄昴觜井柳张轸亢房尾斗","奎胃毕参鬼星翼角氐心箕牛","娄昴觜井柳张轸亢房尾斗女","胃毕参鬼星翼角氐心箕牛虚","昴觜井柳张轸亢房尾斗女危","毕参鬼星翼角氐心箕牛虚室","觜井柳张轸亢房尾斗女危壁","参鬼星翼角氐心箕牛虚室奎","井柳张轸亢房尾斗女危壁娄","鬼星翼角氐心箕牛虚室奎胃","柳张轸亢房尾斗女危壁娄昴","星翼角氐心箕牛虚室奎胃毕","张轸亢房尾斗女危壁娄昴觜","翼角氐心箕牛虚室奎胃毕参","轸亢房尾斗女危壁娄昴觜井","角氐心箕牛虚室奎胃毕参鬼","亢房尾斗女危壁娄昴觜井柳","氐心箕牛虚室奎胃毕参鬼星","房尾斗女危壁娄昴觜井柳张","心箕牛虚室奎胃毕参鬼星翼","尾斗女危壁娄昴觜井柳张轸","箕牛虚室奎胃毕参鬼星翼角","斗女危壁娄昴觜井柳张轸亢","牛虚室奎胃毕参鬼星翼角氐","女危壁娄昴觜井柳张轸亢房","虚室奎胃毕参鬼星翼角氐心","危壁娄昴觜井柳张轸亢房尾"]
def julian_jdn(y,m,d):
    a=(14-m)//12
    y=y+4800-a
    m=m+12*a-3
    return d+(153*m+2)//5+365*y+y//4-32083
def t28(m,d): return H[(10+2*(m-1)+d-1)%28]
def f27(m,d): return S[(S.index(A[m-1])+d-15)%27]
def palace(m,h): return ((2+m-1-h)%12,(2+m-1+h)%12)
def check():
    J=julian_jdn(1368,12,11)
    assert J==2221065 and julian_jdn(1369,1,7)==2221092
    obs={21:"星",22:"张",23:"翼",24:"轸",25:"角",26:"亢",28:"房",29:"心"}
    phi=(H.index(obs[28])-(J+27))%28
    assert phi==11
    assert all(H[(J+d-1+phi)%28]==x for d,x in obs.items())
    assert H[(J+26+phi)%28]=="氐" # source missing, not scored
    assert (J+49)%60==34 and (J+27+49)%60==1 and (J+27)%7==6
    assert (169-49)%60==0 and (10+169-11)%28==0
    assert (16-171309)%28==11
    assert len(ROWS)==30 and all(len(x)==12 for x in ROWS)
    assert all(ROWS[d-1][m-1]==t28(m,d) for m in range(1,13) for d in range(1,31))
    assert sum(t28(m,d)==f27(m,d) for m in range(1,13) for d in range(1,31))==0
    assert [t28(12,d) for d in [1,15,30]]==["心","毕","尾"]
    assert [f27(12,d) for d in [1,15,30]]==["虚","星","室"]
    assert all((b-a)%12==1 for m in range(1,13) for h in range(12)
               for a,b in zip(palace(m,h),palace(m%12+1,h)))
    assert palace(6,3)==(4,10) and palace(7,3)==(5,11)
    return dict(status="E1_CONDITIONAL_PASS",almanac_JDN_phase=phi,anchor=1,
        same_fragment_holdout=7,missing_day27_prediction="氐",separate_artifact_holdout=0,
        phase420=169,guanchen_conditional_K_mod28=16,
        juan1_table_match=360,juan1_juan2_same_names=0,
        T2465_12_30_conflict="星 vs 室 / 尾",palace_delta_tests=288,
        date_identification="SCHOLAR_CONDITIONAL_NOT_INDEPENDENT_WEEKDAY_VALIDATION",
        S1=0,E3=0,E4=0,E5="OPEN",remote_CI="NOT_RUN")
if __name__=="__main__":
    print(json.dumps(check(),ensure_ascii=False,indent=2))
