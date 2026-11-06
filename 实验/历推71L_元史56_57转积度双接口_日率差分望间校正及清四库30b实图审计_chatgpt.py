#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推71L：元史56/57原文变量调用——不是把所有月行问题简化成同一条线性内插。

来源（古算术文字与点校文字分别分级）：
《元史》卷56：
  求加時及夜半月度：「置其日入轉算外轉定分，以定朔弦望小餘乘之，如日法而一」
  求每日轉定度：「累計每定程相距日下轉積度，與晨昏定程相減，餘以相距日數除之，
                    為日差；...以加減每日轉〔定〕分，為轉定度」
《元史》卷57：
  求定朔望加時入交積度：「以定朔望加時入轉遲疾度遲減疾加之」
来源：https://zh.wikisource.org/wiki/元史/卷056
      https://zh.wikisource.org/wiki/元史/卷057
「〔定〕」属现代点校依据金大明历补字，不能当未经编辑原刻实证。

实物图像（清文渊阁，非洪武）：
  卷56第30b WYG0293-0146b 的影像本轮首次从数字目录的图片链接取得。
  第26/27日积度的小字初读331.12/345.61，谨慎标作
  QING_FIRST_READ_NEEDS_INDEPENDENT_RECHECK；不当原明刻。
  第29a日6=1373和第30a日19=4.56为69L的既有较清楚目读。
  图源 https://c.sou-yun.com/kanripoimgs/KR2a0036/WYG0293/WYG0293-0146b.png

本程序只证明下面的数学命题：
 A) 同一表有至少三种明确文字指定的变量用途，不能随意合并；
 B) C26/C27两格的旧-校误差 e26=-.01,e27=+.20，对按相邻C差
    反推日行率，分别是日25:-.01、26:+.21、27:-.20古度/日。
 C) 25->28三日的累计弧旧-新差归零，虽内部各日率可互相抵消；
 D) 若《求每日转定度》“望间晨昏定程”取固定目标T、用一个端点累计
    差P=C_b-C_a，平均日差 k=(T-P)/(b-a)，则改变端点旧字可以使
    整个区间全部日率同改-k，而非仅改日25/26/27；具体历史分段含
    朔弦望实际加时和残日，不能将整数端点玩具等同古算原法。
 E) 卷57的月纬接口直接写“入转迟疾度”，未写“取积度相邻内插”。
    故70L的22/215是某个预设ACC_LINEAR模型条件结果，
    不是整套历史计算路径已被证明的全部影响域。
 F) 不能用把C旧字改而r、Delta不改造成不闭合的表，冒称古代
    有意设计的天文模型；此处仅把它作为传抄异文的消融检验。

需要同目录65L庚午冻结表验证全部28行，但不要求61L重新拟合。
Python标准库Fraction，无NASA/现代食型参与。代码不做原刻视觉OCR。
"""
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
import importlib.util

def load65():
    p=Path(__file__).with_name("历推65L_庚午月行28日双精度基准_全表恒等与三月食内插负控_chatgpt.py")
    if not p.is_file():
        raise FileNotFoundError("找不到冻结65L表，禁止硬编码伪通过："+str(p))
    spec=importlib.util.spec_from_file_location("frozen65L",p)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

@dataclass(frozen=True)
class GlyphStatus:
    day:int
    field:str
    qing_leaf:str
    qing_reading:str
    critical_old:str
    critical_new:str
    first_read_needs_recheck:bool
    early_ming_original_checked:bool
    image_url:str

EVIDENCE=[
 GlyphStatus(6,"转定分","29a","1373","1733","1373",False,False,
             "https://c.sou-yun.com/kanripoimgs/KR2a0036/WYG0293/WYG0293-0145c.png"),
 GlyphStatus(19,"迟度","30a","4.56","4.56","4.57",False,False,
             "https://c.sou-yun.com/kanripoimgs/KR2a0036/WYG0293/WYG0293-0146a.png"),
 GlyphStatus(26,"转积度","30b","331.12","331.11","331.12",True,False,
             "https://c.sou-yun.com/kanripoimgs/KR2a0036/WYG0293/WYG0293-0146b.png"),
 GlyphStatus(27,"转积度","30b","345.61","345.81","345.61",True,False,
             "https://c.sou-yun.com/kanripoimgs/KR2a0036/WYG0293/WYG0293-0146b.png"),
]

DEPENDENCIES={
    "加时及夜半月度":("转定分","定朔弦望小余","日法","定朔弦望加时月度"),
    "每日转定度":("转积度","晨昏定程","相距日数","每日转定分"),
    "月去黄道度":("定望入交积度","定望入转迟疾度","交象度","交中度")
}
def main():
    t=load65()
    t.source_checks()
    assert len(EVIDENCE)==4
    assert sum(v.first_read_needs_recheck for v in EVIDENCE)==2
    assert not any(v.early_ming_original_checked for v in EVIDENCE)
    assert len({item for args in DEPENDENCIES.values() for item in args})>=8
    # All 4 Qing image readings to-date use exactly 3 Qing photographic page images,
    # not 4 independent historical manuscripts.
    assert len(set(v.image_url for v in EVIDENCE))==3
    for glyph in EVIDENCE:
        assert glyph.qing_reading in (glyph.critical_old,glyph.critical_new)
        print("QING_IMAGE_FIRST_READ",glyph.day,glyph.field,glyph.qing_reading,
              "recheck",glyph.first_read_needs_recheck,glyph.qing_leaf)
    # c errors for each daily *start* day, 1-based
    e={day:F(0) for day in range(1,29)}
    e[26]=F("-0.01")
    e[27]=F("0.20")
    C=t.ACC[:]
    old=C[:]
    for day in (26,27):old[day-1]+=e[day]
    assert old[25]==F("331.11") and old[26]==F("345.81")
    assert C[25]==F("331.12") and C[26]==F("345.61")
    observed={}
    for day in range(1,28):
        # No fabricated day29 endpoint; day28 deliberately outside this diff-array.
        d=(old[day]-old[day-1])-(C[day]-C[day-1])
        assert d==e[day+1]-e[day]
        observed[day]=d
    changed={k:v for k,v in observed.items() if v!=0}
    assert changed=={25:F("-0.01"),26:F("0.21"),27:F("-0.20")}
    assert sum(changed.values())==0
    assert sum(old[k]-old[k-1] for k in (25,26,27)) == old[27]-old[24]
    assert sum(C[k]-C[k-1] for k in (25,26,27)) == C[27]-C[24]
    assert old[27]-old[24] == C[27]-C[24] == F("43.43")
    print("DIFFERENCE_DAILY_RATE_OLD_MINUS_CRITICAL",changed)
    print("TELESCOPE 25->28 Δ cumulative =",e[28]-e[25])
    # Conditional daily correction from endpoints, for a FIXED target T:
    # k_old - k_crit = -((e_b-e_a)/(b-a)).
    def shift(a,b):
        assert 1<=a<b<=28
        return -(e[b]-e[a])/F(b-a)
    expected={
        (25,28):F(0),        # both endpoints untouched: interior copy errors cancel
        (25,27):F("-0.10"),  # 0.20 error at endpoint spread over two days
        (26,28):F("-0.005"), # -0.01 at first endpoint spreads over two days
        (24,26):F("0.005"),  # same -0.01 at final endpoint, opposite sign
        (24,28):F(0)
    }
    for (a,b),want in expected.items():
        got=shift(a,b)
        assert got==want
        assert F(b-a)*got == -(e[b]-e[a])
        print("CONDITIONAL_ENDPOINT_DISTRIBUTION",a,b,"days",b-a,"rate shift",float(got))
    # The number 22/215 was established only for 70L's local C linear interpolation
    # model. We assert no cardinality for historical '每日轉定度': its endpoints and
    # allowed sub-day fractions are not available in this script.
    assert ("转积度" in DEPENDENCIES["每日转定度"]
            and "转定分" in DEPENDENCIES["每日转定度"])
    assert ("定望入转迟疾度" in DEPENDENCIES["月去黄道度"]
            and "转积度" not in DEPENDENCIES["月去黄道度"])
    print("PASS 3 distinct input pathways and no fabricated historical 22/215 total.")
    print("LIMIT Qing glyph day26/day27 provisional; Ming original eight glyphs remain 0/8.")
    print("LIMIT examples use integer segment endpoints; not literal ancient full calculation.")
    print("LIMIT source emendation 轉〔定〕分 in '每日轉定度' is modern critical edition.")
if __name__=="__main__":
    main()
