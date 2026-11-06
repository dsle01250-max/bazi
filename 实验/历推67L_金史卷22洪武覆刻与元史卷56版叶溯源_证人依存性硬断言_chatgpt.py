#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推67L：古历算表先做卷级/叶级见证树，不把百衲本混版充元刻史证。

纯标准库断言；只输出已经受到可靠版本学研究支持的结论。
“存在扫描文件”与“亲眼审阅其中具体表格页”是两个不同的证据状态。

来源：
Ren Wenbiao 2016，《金史》版本源流考，国家图书馆馆刊105(1):147-176，
 https://nclfile.ncl.edu.tw/files/201609/9b4ae0d8-d138-4c42-be76-720203b85716.pdf
 关键纸页：152-153，所用至正初刻本78国图卷+1新见卷；
 百衲本实际初刻79含目录两卷/洪武覆刻58。
Chen Xiaowei 2022，《百衲本〈金史〉影印洪武覆刻本补版叶及修润问题》；
 https://gwh.pku.edu.cn/info/1239/1327.htm
 及文章 https://m.thepaper.cn/detail/21124283
Zhang Liang 2025，《〈元史〉成书与流传研究》，上海古籍出版社；
 https://history.fudan.edu.cn/info/1423/21802.htm
Zhang Liang interview 2026-04-27，
 https://m.thepaper.cn/newsDetail_forward_33010198

严禁：
1. 说“百衲本《金史》卷22就是元1345至正初刻的原叶”。
2. 说“百衲本《元史》卷56确定是洪武原叶”；具体卷/叶尚未逐叶验。
3. 将若干基于同一木板的印次或多个现代网站当独立证人。
4. 将已知八处现代校勘记旧字当“本人亲眼核原刻”。
"""
from dataclasses import dataclass
from typing import Literal

# 金史卷20=志第一，卷21=志第二，卷22=志第三。
JINSHI_LISHU_CHAPTER=22
JINSHI_LISHU_ZHI_NUMBER=3
assert JINSHI_LISHU_CHAPTER-19==JINSHI_LISHU_ZHI_NUMBER

# Ren 2016 p.153 甲/乙两组旧内阁至正本“志”部留存清单；
# 甲本清单：志5、6、8、16、17、20..27、30、31、33、34、36..38；
# 乙本清单：志7、9、10、14..19、21..26、29、32..34、36..39。
ZHIZHENG_A_ZHI={5,6,8,16,17,*range(20,28),30,31,33,34,36,37,38}
ZHIZHENG_B_ZHI={7,9,10,*range(14,20),*range(21,27),
                29,32,33,34,*range(36,40)}
# Ren 2016 p.152 另核卷32志13采用其他至正原本；
# 非此清单的其余印本不构成百衲《金史》卷22所用元刻卷的证据。
EXTRA_BAINA_ZHIZHENG_CHAPTERS={32}
assert JINSHI_LISHU_ZHI_NUMBER not in (ZHIZHENG_A_ZHI|ZHIZHENG_B_ZHI)
assert JINSHI_LISHU_CHAPTER not in EXTRA_BAINA_ZHIZHENG_CHAPTERS
assert 79+58==137 # 金史正文135卷 + 目录2卷
print("PASS: Baina Jinshi ch22 is assigned to Hongwu-reprint portion, not extant Zhizheng image.")

# Ren 2016 p.158 n.9; Chen 2022, 8补版叶：
HONGWU_RECARVED_LEAVES={
 (16,2),(20,13),(20,16),(20,18),
 (68,4),(70,6),(70,10),(71,11)
}
assert len(HONGWU_RECARVED_LEAVES)==8
assert not any(chapter==22 for chapter,leaf in HONGWU_RECARVED_LEAVES)
print("PASS: chapter22 is not within the eight *known* later replacement leaves.")
print("HOLD: Baina image may have pen retouching; image not directly collated to actual plate.")

@dataclass(frozen=True)
class Witness:
    ref: str
    book: str
    dated_layer: str
    lineage: str
    physical_leaf_checked: bool
    date_or_leaf_exact: bool

WITNESSES=[
 Witness("J_ZHIZHENG_1345","金史","至正初刻","J_ancestor",False,False),
 Witness("J_HONGWU_1390","金史","洪武覆刻","J_plate_recopy",False,False),
 Witness("J_BAINA_CH22","金史","百衲影印洪武覆刻系统","J_plate_recopy",False,True),
 Witness("Y_HONGWU_ZHEJ","元史","洪武全本（浙图善000022）","Y_hongwu_plate",False,False),
 Witness("Y_HONGWU_SHANGHAI","元史","洪武全本（上图线善758293-332）","Y_hongwu_plate",False,False),
 Witness("Y_NANJIAN","元史","嘉靖南监（含旧洪武板片/后补板）","Y_mixed_plate",False,False),
 Witness("Y_BAINA_CH56","元史","百衲洪武+南监配补；第56卷具体叶未知","Y_unknown_leaf",False,False),
]
assert next(w for w in WITNESSES if w.ref=="J_BAINA_CH22").lineage=="J_plate_recopy"
assert next(w for w in WITNESSES if w.ref=="Y_BAINA_CH56").lineage=="Y_unknown_leaf"
assert len({w.lineage for w in WITNESSES if w.book=="元史"})==3
assert not any(w.physical_leaf_checked for w in WITNESSES)

# 66L 已知八原异文来自现代校勘记对旧字的回报，不是当前会话
# 对各原版扫描叶的目视校读。载录为待验条目，不充当初刻直证。
VARIANTS=[
 ("金",3,"转积度","29.51","29.25"),
 ("金",7,"转积度","80.61","85.61"),
 ("金",8,"疾度","5.19","5.49"),
 ("金",9,"疾度","5.32","5.33"),
 ("元",6,"转定分","1733","1373"),
 ("元",19,"迟度","4.56","4.57"),
 ("元",26,"转积度","331.11","331.12"),
 ("元",27,"转积度","345.81","345.61"),
]
assert len(VARIANTS)==8

def direct_engraving_claim_allowed(ref):
    """反向规则：没有具体原叶的可靠影像逐格辨认，不得声称已亲验原刻。"""
    w=next(w for w in WITNESSES if w.ref==ref)
    return w.physical_leaf_checked and w.date_or_leaf_exact

assert all(not direct_engraving_claim_allowed(w.ref) for w in WITNESSES)
print("PASS: none of 8 historical raw readings is claimed as independently eye-checked engraved leaf.")

def independent_witness_count(refs):
    """只做最粗层板片聚类。不能拿此函数给出最终谱系置信度。"""
    return len({next(w for w in WITNESSES if w.ref==ref).lineage
                for ref in refs})

assert independent_witness_count(["J_HONGWU_1390","J_BAINA_CH22"])==1
assert independent_witness_count(["Y_HONGWU_ZHEJ","Y_HONGWU_SHANGHAI"])==1
print("PASS: same woodblocks/reprints are not independent algorithmic witnesses.")

# Physical-leaf target rather than unverifiable global title-level target.
TO_CHECK=[
 ("金史","卷22","八旧字对应四行","百衲本洪武覆刻叶（查描润）"),
 ("金史","卷22","八旧字对应四行","另馆洪武原本第几叶，待定位"),
 ("元史","卷56","第6、19、26、27日","浙江图书馆善000022洪武本"),
 ("元史","卷56","第6、19、26、27日","上海图书馆线善758293-332洪武本"),
 ("元史","卷56","第6、19、26、27日","百衲本该叶原版型待定"),
]
for book,chapter,rows,source in TO_CHECK:
    print("HOLD original leaf:",book,chapter,rows,"=>",source)

print("PASS version metadata and negative controls; historical glyph audit still OPEN.")
