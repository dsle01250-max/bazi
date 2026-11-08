#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推112L：庚午元历下注的版刻-卷属-书叶三道取证闸门；只验证取证规则。"""
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Evidence:
    name: str
    family: str
    edition_verified: bool
    claimed_volume: int | None
    observed_total_volume: int | None
    target_leaf_read: bool
    note_on_target_leaf_read: bool

W = (
    Evidence("元史57四库文字", "YUAN_TRANSCRIPTION", False, 57, None, False, False),
    Evidence("古今图书集成40及其第28册扫描", "GUJIN_DERIVATIVE", False, 40, 40, False, False),
    Evidence("日本内阁文库别000-0001雍正铜活字", "COPPER_JAPAN", True, None, None, False, False),
    Evidence("故宫博物院雍正铜活字", "COPPER_BEIJING", True, None, None, False, False),
    Evidence("明内府抄本元史第61册误索引", "MING_PALACE_COPY", True, 57, 169, True, False),
    Evidence("国立国会图书馆明洪武元史嘉靖补版候选", "HONGWU_NCL", True, None, None, False, False),
)
# Note: "国立国会图书馆" is not the owner of Taiwan's NCL; see 112L correction below.
W = tuple(replace(w, name="台湾国家图书馆洪武刊嘉靖南监修补本候选")
          if w.family == "HONGWU_NCL" else w for w in W)

def eligible_original_note(w: Evidence) -> bool:
    return bool(w.edition_verified and w.observed_total_volume == 57
                and w.target_leaf_read and w.note_on_target_leaf_read)

def tests():
    assert W[4].claimed_volume == 57 and W[4].observed_total_volume == 169
    assert not eligible_original_note(W[4])  # "列传第五十七" ≠ "元史总卷五十七"
    assert len({w.family for w in W}) == len(W)
    assert sum(eligible_original_note(w) for w in W) == 0
    assert not eligible_original_note(W[2]) and not eligible_original_note(W[3])
    # Future genuine Hongwu57 leaf with note: would prove early witness, not Yuan authorship.
    future = replace(W[5], observed_total_volume=57, target_leaf_read=True,
                     note_on_target_leaf_read=True)
    assert eligible_original_note(future)
    print("PASS: metadata chapter-number collision rejected; 0 authentic early target-note leaves inspected")
    print("MING_PALACE_VOLUME61: physical page 王伯胜 = 元史卷169 / 列传第五十六, not 历志卷57")
    print("EARLY_TARGET_NOTE_WITNESS: UNKNOWN; YUAN_AUTHORSHIP: UNKNOWN")
    print("Modern clones, facsimiles and imprints are not independent early-page observations")

if __name__ == "__main__":
    tests()
