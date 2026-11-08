#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推113L: 《元史》卷57早印源证判别；不臆造未读的目标书叶。

边界：
  浙江图书馆洪武本第26册的书册索引已确定（志第九=总卷57），但目标叶未读。
  国图A01173的存卷目录包含志第五至十二，目标叶未读。
  同版片洪武印本是两份物理书叶，却非两条独立撰书传统。
  后世缩印/OCR是衍生文本，不重复累计成独立早本文证。
作者：ChatGPT-Web；2026-11-08。
"""
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Witness:
    name: str
    copy_id: str
    plate_family: str
    century: int
    contents_contains_zhijiu: bool
    target_leaf_opened: bool
    target_note_read: bool
    plate_verified_on_target: bool
    transcription_read: bool = False
    explicitly_derived_from: str | None = None

    def textual_note_attested(self):
        return self.target_leaf_opened and self.target_note_read

    def hongwu_note_attested(self):
        return (self.textual_note_attested() and self.plate_verified_on_target
                and self.plate_family == 'HONGWU_1370')

W = (
    Witness('浙江图书馆善000022，第26册志第九','ZJ-000022-v26', 'HONGWU_1370', 14, True, False, False, False),
    Witness('国图A01173洪武残本，存志五至十二','NLC-A01173','HONGWU_1370',14,True,False,False,False),
    Witness('台湾国图01627洪武配嘉靖补板','NCL-01627','HONGWU_OR_JIAJING',14,True,False,False,False),
    Witness('北京国子监万历三十年本，第16册含总卷57','NLC-WANLI-v16','WANLI_1602',17,True,False,False,False),
    Witness('古今图书集成卷40缩印/数字转录','GJ-40','GJ_QING_DERIVATIVE',18,True,False,False,False,True,'YUAN_TRANSMITTED_TEXT'),
    Witness('四库电子元史57带注文字','SKQS-YS57','YUAN_TRANSMITTED_TEXT',18,True,False,False,False,True),
    Witness('明内府抄本第61册误命中列传57','NLC-CBM0337-v61','MING_BIOGRAPHY',15,False,True,False,False)
)

def distinct_plate_families_note_attested(witnesses):
    return {w.plate_family for w in witnesses if w.textual_note_attested()}

def tests():
    assert W[0].contents_contains_zhijiu and W[1].contents_contains_zhijiu
    assert W[0].copy_id != W[1].copy_id
    assert W[0].plate_family == W[1].plate_family  # separate books, SAME block-cutting lineage
    assert not any(w.hongwu_note_attested() for w in W)
    assert W[-1].target_leaf_opened and not W[-1].contents_contains_zhijiu
    assert W[5].transcription_read and not W[5].textual_note_attested()
    assert not distinct_plate_families_note_attested(W)
    assert sum(w.transcription_read for w in W)==2
    # Reading one original leaf would prove that physical edition's text only,
    # not the original Yuan author or an independent invention of the algorithm.
    hypothetical_zj = replace(W[0],target_leaf_opened=True,target_note_read=True,plate_verified_on_target=True)
    assert hypothetical_zj.hongwu_note_attested()
    with_future = (hypothetical_zj,)+W[1:]
    assert sum(w.hongwu_note_attested() for w in with_future)==1
    hypothetical_nlc = replace(W[1],target_leaf_opened=True,target_note_read=True,plate_verified_on_target=True)
    assert hypothetical_nlc.hongwu_note_attested()
    assert len({hypothetical_zj.plate_family,hypothetical_nlc.plate_family}) == 1
    # Don't overwrite 'one plate tradition' with 'two independent textual traditions'.
    print('PASS: 113L all-source gates and derivative-dependency regression.')
    print('Located original-print target VOLUME: Zhejiang v26 / 志九 / total卷57; National Library A01173 holds 志五—十二')
    print('Original Hongwu target LEAF and NOTE observed: NO; transmitted ELECTRONIC text: YES')
    print('Physical candidate copies: 2; independent plate traditions: 1')
    print('Earliest note author: UNKNOWN; exact year note first carved: UNKNOWN')

if __name__=='__main__':
    tests()
