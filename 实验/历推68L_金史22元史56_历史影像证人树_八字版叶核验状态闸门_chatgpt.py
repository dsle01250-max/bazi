#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推68L：具体历史影像目录、版片谱系与八格逐叶核验状态闸门。

重要区别：
1. 一个PDF/数字影像有明确卷册 ≠ 已目视到目标叶/表字。
2. 同源板片两个印本 ≠ 两次算法独立观察。
3. 影印可能被描润；文字OCR ≠ 木刻字形直接证据。
4. 本代码断言当前八格历史原刻读数均为“未核”，禁止自动升级。

以真实Source ID而非网站域名唯一标识证人。
"""
from dataclasses import dataclass
from fractions import Fraction as F
from typing import Optional

@dataclass(frozen=True)
class Witness:
    key: str
    book: str
    target_volume: int
    book_year: str
    physical_ed: str
    scan_url: str
    plate_lineage: str
    collection_id: str
    known_cover: bool
    leaf_index: Optional[str]
    direct_target_glyph_checked: bool
    caveat: str

WITNESSES=(
 Witness("J_HARVARD_BEIJIAN", "金史",22,"1595—1606",
         "明北京國子監刊(北監本)",
         "https://commons.wikimedia.org/wiki/File:Harvard_drs_18803935_金史_v.6.pdf",
         "J_BEIJIAN_from_NANJIAN", "Harvard drs 18803935 / Harvard-Yenching T2456/21 vol.6",
         True,None,False,
         "封面已目视：卷二十之二十三；第3/7/8/9日原字未定位/未目校；北監本仍源于前系统"),
 Witness("J_BAINA_HONGWU", "金史",22,"明洪武覆刻；1931百衲影印",
         "百衲使用洪武覆刻版(非元至正本卷22)",
         "https://commons.wikimedia.org/wiki/Category:百衲本二十四史",
         "J_HONGWU_from_ZHIZHENG", "百衲《金史》卷22；具體影印冊和葉未核",
         False,None,False,"可能经百衲描润；已证卷级底本归属而未核具体叶"),
 Witness("J_NAJDA_3200044", "金史",22,"尚未校定",
         "日本内閣文庫著录：金史 志第1—5（含志三）",
         "https://commons.wikimedia.org/wiki/Category:金史",
         "J_UNKNOWN", "NAJDA-320-0044 志第1-5",
         False,None,False,
         "有目录型扫描名称，未校原刻版本/原叶可读性，不计独立早期证据"),
 Witness("Y_HARVARD_NANJING", "元史",56,
         "洪武1370祖版片; 嘉靖1530—31/万历/天启1623递修",
         "南京國子監遞修本；卷60—65为抄配",
         "https://commons.wikimedia.org/wiki/File:Harvard_drs_20069062_元史_v.10.pdf",
         "Y_HONGWU_NANJIAN_MIXED", "Harvard drs 20069062 / Harvard-Yenching T2700 3933",
         False,None,False,
         "已核整套书藏书目录，v10只是待检索候选；不能宣称卷56在v10或原洪武板片"),
 Witness("Y_ZHEJIANG_HONGWU", "元史",56,"明洪武版片/后世印次",
         "浙江图书馆无补板完整洪武本",
         "https://history.zjlib.cn/",
         "Y_HONGWU_PLATE", "浙江图书馆 善000022",
         False,None,False,"张良2025/2026报告的馆藏证据，本轮未取得第56卷画像"),
 Witness("Y_SHANGHAI_HONGWU", "元史",56,"明洪武版片/后世印次",
         "上海图书馆无补板完整洪武本",
         "https://m.thepaper.cn/newsDetail_forward_33010198",
         "Y_HONGWU_PLATE", "上海图书馆 线善758293-332",
         False,None,False,
         "同板片不同印本非独立算法证人；卷56原叶未目校"),
 Witness("Y_WYG_SIKU", "元史",56,"清乾隆《文淵閣四庫全書》",
         "文渊阁四库抄写/影印系统",
         "https://hhl.cnkgraph.com/Book/2440/KR2a0036_056",
         "Y_QING_SIKU_COPY", "WYG0293-0145c; WYG0293-0146a; WYG0293-0146b",
         False,"卷56 29a/30a/30b表格所在面索引",False,
         "叶面已由网页目录精确定位，图像链接超时未能辨字；属晚出见证"),
)
VARIANTS=(
 ("金",3,"转积度",F("29.51"),F("29.25")),
 ("金",7,"转积度",F("80.61"),F("85.61")),
 ("金",8,"疾度",F("5.19"),F("5.49")),
 ("金",9,"疾度",F("5.32"),F("5.33")),
 ("元",6,"转定分",F(1733),F(1373)),
 ("元",19,"迟度",F("4.56"),F("4.57")),
 ("元",26,"转积度",F("331.11"),F("331.12")),
 ("元",27,"转积度",F("345.81"),F("345.61")),
)

def check():
    assert len(VARIANTS)==8
    assert len({w.key for w in WITNESSES})==len(WITNESSES)
    assert len([v for v in VARIANTS if v[0]=="金"])==4
    assert len([v for v in VARIANTS if v[0]=="元"])==4
    gold=next(w for w in WITNESSES if w.key=="J_HARVARD_BEIJIAN")
    assert gold.target_volume==22 and gold.known_cover and not gold.direct_target_glyph_checked
    assert "v.6.pdf" in gold.scan_url
    y=next(w for w in WITNESSES if w.key=="Y_HARVARD_NANJING")
    assert y.target_volume==56 and not y.known_cover
    assert not any(w.direct_target_glyph_checked for w in WITNESSES)
    # Only two named complete 洪武 holdings, but SAME plate lineage.
    z=next(w for w in WITNESSES if w.key=="Y_ZHEJIANG_HONGWU")
    s=next(w for w in WITNESSES if w.key=="Y_SHANGHAI_HONGWU")
    assert z.plate_lineage==s.plate_lineage=="Y_HONGWU_PLATE"
    # Four Yuan variants are still NOT checked in any Ming leaf.
    for book,row,field,old,new in VARIANTS:
        assert old!=new
        relevant=[w for w in WITNESSES if w.book==book]
        assert relevant and all(not w.direct_target_glyph_checked for w in relevant)
        print("OPEN_GLYPH",book,row,field,"校勘记旧读",old,"校读",new,
              "historic edition candidates",len(relevant))
    # Four distinct statuses, not a fabricated 8/8 success:
    counts={
        "historical_scan_collection_located":len(WITNESSES),
        "specific_physical_cover_eye_checked":sum(w.known_cover for w in WITNESSES),
        "historical_edition_target_glyph_eye_checked":sum(w.direct_target_glyph_checked for w in WITNESSES),
        "target_variant_cells":len(VARIANTS)
    }
    assert counts["specific_physical_cover_eye_checked"]==1
    assert counts["historical_edition_target_glyph_eye_checked"]==0
    print("EVIDENCE_STATE",counts)
    print("HOLD: image-page URL+physical leaf+clear glyph required for E2 direct edit.")
    print("HOLD: original Ming plate source of each Yuan v.56 leaf, even if scans become legible.")

if __name__=="__main__":
    check()
