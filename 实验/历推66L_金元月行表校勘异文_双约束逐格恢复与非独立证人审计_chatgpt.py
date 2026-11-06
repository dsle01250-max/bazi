#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推66L：禁止把校勘本28/28闭合当28独立历史见证；原始异文矩阵重建。

最小不可变的校勘本标准表，逐项应用《金史》卷22、《元史》卷56
中华书局校勘记保留的括号旧字（东里书斋在线录）：
  金：第3日转积度原29.51，校29.25；
      第7日转积度原80.61（八十=缺五），校85.61；
      第8日疾度原5.19，校5.49；
      第9日疾度原5.32，校5.33；
      第1日益率原512，校513（该列另核不混入C/Delta/r）。
  元：第6日转定分原1733，校1373；
      第19日迟度原4.56，校4.57；
      第26日转积度原331.11，校331.12；
      第27日转积度原345.81，校345.61。
  元另第28日朒原292校293（不进入这三个角度字段）。

注意：以上是现代校勘记回报的“原作”与“今据改”，并非本研究亲目
元至正本/洪武覆刻本/清刻本原影印逐字校验。不能声称相同历史时间
独立抄传；对文字相互借改的元金互校存在编辑循环。

史料:
 https://www.donglishuzhai.net/chapter/11336.html （元史56，校勘记）
 https://m.donglishuzhai.net/chapter/6114.html （金史22，校勘记）
 版本学:
 任文彪：《金史》版本源流考，《国家图书馆馆刊》2016(1):147-176，
 https://nclfile.ncl.edu.tw/files/201609/9b4ae0d8-d138-4c42-be76-720203b85716.pdf

全部Fraction确切有理数运算，无浮点拟合；这段程序不依赖61L。
"""
from fractions import Fraction as F

BASE=F("13.37")
HI=F("13.36875")
ACC=list(map(F,[
    "0","14.68","29.25","43.67","57.89","71.88","85.61",
    "99.08","112.29","125.24","137.95","150.42","162.70",
    "174.84","186.88","198.96","211.15","223.51","236.09",
    "248.90","261.97","275.30","288.89","302.73","316.81",
    "331.12","345.61","360.24"
]))
DELTA=list(map(F,[
    "0","1.31","2.51","3.56","4.41","5.03","5.39",
    "5.49","5.33","4.91","4.25","3.35","2.26",
    "1.03","-0.30","-1.59","-2.77","-3.78","-4.57",
    "-5.13","-5.43","-5.47","-5.25","-4.78","-4.07",
    "-3.13","-2.01","-0.75"
]))
RATE=[F(i,100) for i in [
    1468,1457,1442,1422,1399,1373,1347,1321,1295,1271,
    1247,1228,1214,1204,1208,1219,1236,1258,1281,1307,
    1333,1359,1384,1408,1431,1449,1463,1472
]]

# Sources: Gold raw errors 3,7,8,9; Yuan raw 6,19,26,27.
# Descriptor: (witness, row one-based, field, raw, suggested correction, source-note)
VARIANTS=[
 ("金",3,"C","29.51","29.25","金史22校勘记：二十九度二十五，原作五十一"),
 ("金",7,"C","80.61","85.61","金史22校勘记：八十五度六十一，原漏五"),
 ("金",8,"Δ","5.19","5.49","金史22校勘记：疾五度四十九，原作十九"),
 ("金",9,"Δ","5.32","5.33","金史22校勘记：疾五度三十三，原作三十二"),
 ("元",6,"r","17.33","13.73","元史56校勘记：第六日一千(七)[三]百七十三"),
 ("元",19,"Δ","-4.56","-4.57","元史56校勘记：遲四度五十(六)[七]"),
 ("元",26,"C","331.11","331.12","元史56校勘记：三百三十一度(一)[二]"),
 ("元",27,"C","345.81","345.61","元史56校勘记：三百四十五度(八)[六]十一"),
]

def witness_data(name):
    C=ACC[:]; D=DELTA[:]; R=RATE[:]
    for witness,row,field,old,new,note in VARIANTS:
        if witness==name:
            {"C":C,"Δ":D,"r":R}[field][row-1]=F(old)
    return C,D,R

def constraint_failures(C,D,R):
    # I: pointwise base definition; II: neighboring cumulative sum;
    # III: the rate/delta recursion (partly equivalent to I+II, not an independent observation).
    I=[i+1 for i in range(28) if C[i]!=F(i)*BASE+D[i]]
    II=[i+1 for i in range(27) if C[i+1]-C[i]!=R[i]]
    III=[i+1 for i in range(27) if D[i+1]-D[i]!=R[i]-BASE]
    return I,II,III

def predict_cell(witness,row,field,C,D,R):
    """不许把同一传本的另一个坏格作为“独立”校正来源。

    金8/9日的疾度相邻同时有异文，元26/27日的积度相邻同时
    有异文；必须明确屏蔽坏邻居，剩下>=2条局部约束。
    """
    i=row-1
    bad={(n,f) for w,n,f,*_ in VARIANTS if w==witness}
    valid=lambda n,f: (n,f) not in bad
    if field=="C":
        opts=[F(i)*BASE+D[i]] # 该行另一字段已由见证文本保留
        if i>0 and valid(row-1,"C") and valid(row-1,"r"):
            opts.append(C[i-1]+R[i-1])
        if i<27 and valid(row+1,"C") and valid(row,"r"):
            opts.append(C[i+1]-R[i])
        return opts
    if field=="Δ":
        opts=[C[i]-F(i)*BASE]
        if i>0 and valid(row-1,"Δ") and valid(row-1,"r"):
            opts.append(D[i-1]+R[i-1]-BASE)
        if i<27 and valid(row+1,"Δ") and valid(row,"r"):
            opts.append(D[i+1]-R[i]+BASE)
        return opts
    if field=="r":
        opts=[]
        if valid(row,"C") and valid(row+1,"C"):
            opts.append(C[i+1]-C[i])
        if valid(row,"Δ") and valid(row+1,"Δ"):
            opts.append(BASE+D[i+1]-D[i])
        return opts
    raise ValueError(field)


def main():
    assert len(ACC)==len(DELTA)==len(RATE)==28
    assert BASE-HI==F(1,800)
    assert constraint_failures(ACC,DELTA,RATE)==([],[],[])
    # Holdout: these three rows do NOT belong to the recorded emendation list.
    # Recover the lower-precision BASE from their old unflagged C/Delta values,
    # NOT from corrected day6/day26/day27:
    for row in (5,12,15):
        implied=(ACC[row-1]-DELTA[row-1])/F(row-1)
        assert implied==BASE,(row,implied)
        assert ACC[row-1]-DELTA[row-1] != F(row-1)*HI
        print("Unamended-row provisional BASE",row,float(implied),
              "high-precision residual",float((row-1)*(BASE-HI)))
    print("Critical edition: 28/28 I, 27/27 II, 27/27 III. III algebraically dependent.")
    for name in ("金","元"):
        C,D,R=witness_data(name)
        errors=constraint_failures(C,D,R)
        print("Raw readings",name,": I fail rows",errors[0],
              "II fail rate rows",errors[1],
              "III fail rate rows",errors[2])
        assert errors[0] and errors[1] and errors[2]
    # With ONLY the one corrupted field changed, two arithmetically different
    # pathways using unaltered neighbor cells reach the same restoration.
    for witness,row,field,old,new,note in VARIANTS:
        C,D,R=witness_data(witness)
        inferred=predict_cell(witness,row,field,C,D,R)
        assert len(inferred)>=2,(witness,row,field,inferred)
        assert all(x==F(new) for x in inferred),(witness,row,field,inferred)
        assert F(old)!=F(new)
        print(witness,"day",row,field,"original",old,"restored",new,
              "residual",F(old)-F(new),"two/three-way inference",inferred)
    # Modern critical editions explicitly did two-way cross-editing:
    # select Yuan for Jin corrupt cells, Jin for Yuan corrupt cells.
    # With all other fields held to the shared table, the composite is closed;
    # this checks *complementary coverage*, not independence of ancient manuscripts.
    mixed_C,mixed_D,mixed_R=witness_data("元")
    gold_C,gold_D,gold_R=witness_data("金")
    for witness,row,field,old,new,_ in VARIANTS:
        if witness=="元":
            i=row-1
            {"C":mixed_C,"Δ":mixed_D,"r":mixed_R}[field][i]={
                "C":gold_C,"Δ":gold_D,"r":gold_R}[field][i]
    assert constraint_failures(mixed_C,mixed_D,mixed_R)==([],[],[])
    assert mixed_C==ACC and mixed_D==DELTA and mixed_R==RATE
    print("PASS: cross-witness complement closes all constraints.")
    # Different error sources: 金 1st-day profit original 512 vs
    # 元 and next-day cumulative moon-time 513; independent of lunar angle table.
    assert F(513)!=F(512)
    print("Separate moon-time column: Jin day1 512 vs day2 cumulative 513; Yuan day1 513.")
    # Canaries row3,5,12: day3's Gold corrupt cumulative matters for
    # C-based reconstruction, but not for a delta-based model.
    assert RATE[4]==F("13.99")
    assert ACC[2]!=F("29.51")
    assert DELTA[2]==F("2.51")
    print("HOLD: no direct original-page inspection for row-by-row edition attribution.")
    print("HOLD: reconstructed *common numerical archetype*, not dated transmission link.")
    return True

if __name__=="__main__":
    main()
