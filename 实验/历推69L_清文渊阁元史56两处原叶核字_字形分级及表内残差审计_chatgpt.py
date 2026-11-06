#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推69L：文渊阁《元史》卷56清抄本2格字形核读；其余不得冒充古刻。

直接通过可显示的影印原图目读：
  29a https://c.sou-yun.com/kanripoimgs/KR2a0036/WYG0293/WYG0293-0145c.png
  30a https://c.sou-yun.com/kanripoimgs/KR2a0036/WYG0293/WYG0293-0146a.png
  30b WYG0293-0146b.png 仅有图像索引、网页抓图一直超时，不能读字。
原始图像索引 https://hhl.cnkgraph.com/Book/2440/KR2a0036_056

人工视读（对照版式自右向左第n列）：
  清四库29a第6日转定分：一千三百七十三 -> 1373（支持中华校值）；
  清四库30a第19日迟度：四度五十六 -> 4.56（支持中华注旧读）。
清抄本年代晚，不能将其当明洪武早刻，更非元1220年代历书原册。
“同本混留一个校值和一个旧读”是文本现象，不等于两个不同年代
的编辑行为被直接证明。每个字段须保留源叶、图片、版本与信心。

金史卷22哈佛北监第六册仅确认封面“卷20至23”，PDF84.61MB不可整
读；元史哈佛南京递修v9封面“自四十一至四十七”(非卷56候选)；
不能据此猜卷56是v10或v11：须逐册核封面/版心。

本脚本只有源证据登记与历史表内算数检测，不把现代校本当独立观察。
"""
from fractions import Fraction as F
from dataclasses import dataclass

Y_QING="QING_WYG_GLYPH_SEEN"
Y_MING="EARLY_MING_PLATE_GLYPH_SEEN"
NOT="ONLY_MODERN_CRITICAL_APPARATUS"
SCAN_INDEX="INDEX_ONLY_IMAGE_TIMED_OUT"

@dataclass(frozen=True)
class Attestation:
    book: str
    day: int
    field: str
    old: str
    critical: str
    qing_seen: bool = False
    qing_reading: str = ""
    qing_leaf: str = ""
    qing_img_url: str = ""
    ming_early_seen: bool = False
    confidence: str = "NOT_SEEN"

VARIANTS=[
 Attestation("金史",3,"转积度","29.51","29.25"),
 Attestation("金史",7,"转积度","80.61","85.61"),
 Attestation("金史",8,"疾度","5.19","5.49"),
 Attestation("金史",9,"疾度","5.32","5.33"),
 Attestation("元史",6,"转定分","1733","1373",True,"1373","卷56 第29a",
    "https://c.sou-yun.com/kanripoimgs/KR2a0036/WYG0293/WYG0293-0145c.png",
    False,"HIGH_CLEAR_IMAGE"),
 Attestation("元史",19,"迟度","4.56","4.57",True,"4.56","卷56 第30a",
    "https://c.sou-yun.com/kanripoimgs/KR2a0036/WYG0293/WYG0293-0146a.png",
    False,"HIGH_CLEAR_IMAGE"),
 Attestation("元史",26,"转积度","331.11","331.12"),
 Attestation("元史",27,"转积度","345.81","345.61"),
]

def check():
    assert len(VARIANTS)==8
    q=[x for x in VARIANTS if x.qing_seen]
    assert len(q)==2
    assert all(x.qing_img_url.startswith("https://c.sou-yun.com/") and x.qing_leaf
               for x in q)
    assert not any(x.ming_early_seen for x in VARIANTS)
    d6=next(v for v in q if v.day==6)
    d19=next(v for v in q if v.day==19)
    assert F(d6.qing_reading)==F(d6.critical)==F(1373)
    assert F(d19.qing_reading)==F(d19.old)==F("4.56")
    assert F(d19.qing_reading)!=F(d19.critical)
    # Table arithmetic is merely a separate E1 structural test, not a
    # replacement for image evidence.
    base=F("13.37")
    c6,c7=F("71.88"),F("85.61")
    assert c7-c6==F(d6.qing_reading,100)
    assert c7-c6!=F(d6.old,100)
    # n=19, cumulative 236.09; delta is NEGATIVE for 迟.
    c19=F("236.09")
    expected=c19-F(18)*base
    assert expected==-F("4.57")
    qing_signed=-F(d19.qing_reading)
    assert qing_signed==-F("4.56")
    residual=c19-(F(18)*base+qing_signed)
    assert residual==-F("0.01")
    assert c19-(F(18)*base-F(d19.critical))==0
    for v in VARIANTS:
        if v.qing_seen:
            print("GLYPH_SEEN_QING",v.book,v.day,v.field,
                  v.qing_reading,v.qing_leaf,v.qing_img_url)
        else:
            print("OPEN_GLYPH",v.book,v.day,v.field,
                  "critical_app_old",v.old,"critical_app_new",v.critical)
    print("Qing WYG original-image glyphs inspected:",len(q),"/8")
    print("Early Ming engraved glyphs inspected:",sum(x.ming_early_seen for x in VARIANTS),"/8")
    print("D6 critical 1373 fits adjacent accumulation; old 1733 fails by 3.60 ancient degrees.")
    print("D19 Qing signed -4.56 leaves +0.01 discrepancy in delta, residual C19-(18*13.37-4.56)=",residual)
    print("IMPORTANT: one late manuscript with two readings != two independent early-print witnesses.")
    print("HOLD: Yuan day26/27 Qing 30b timed out; Jin day3/7/8/9 historical page not reached.")
    print("HOLD: Harvard Yuan v9 cover excludes 56; v10/v11 leaf position not yet verified.")

if __name__=="__main__":
    check()
