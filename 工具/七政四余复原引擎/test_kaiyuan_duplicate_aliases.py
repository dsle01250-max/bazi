#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from kaiyuan_duplicate_aliases import (
    KAIYUAN_ALIAS_TO_CANONICAL,
    canonical_chapter_number,
    is_kaiyuan_alias_filename,
)

assert len(KAIYUAN_ALIAS_TO_CANONICAL) == 15
for alias, canonical in KAIYUAN_ALIAS_TO_CANONICAL.items():
    assert is_kaiyuan_alias_filename(alias), alias
    assert not is_kaiyuan_alias_filename(canonical), canonical
    assert canonical_chapter_number(int(alias[2:-4])) == int(canonical[2:-4])
for chapter in (583, 1112, 1256, 1656, 1665, 2043, 2201):
    assert canonical_chapter_number(chapter) == chapter
print("KAIYUAN_ALIAS_DEDUP_TEST success: 15 aliases map to 15 canonical chapters")
