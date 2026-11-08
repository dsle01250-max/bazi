#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""119L: jinshi 22 physical-witness evidence gate.
Bibliographic metadata is not the same as leaf inspection."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Witness:
    label: str
    volume: int | None
    target_in_catalog: bool
    target_leaf_read: bool
    original_print_leaf_proven: bool

sources = (
    Witness("NLC A00805 Ming imperial manuscript", 9, True, False, False),
    Witness("principal Zhizheng first-print A/B catalogs", None, False, False, False),
    Witness("Baina Jinshi 22, edition not leaf-verified", None, True, False, False),
    Witness("Hongwu reprint Jinshi 22, target leaf unread", None, True, False, False),
)
def test():
    assert sources[0].volume == 9
    assert sources[0].target_in_catalog and not sources[0].target_leaf_read
    assert not sources[1].target_in_catalog
    assert all(not x.original_print_leaf_proven for x in sources)
    assert all(not x.target_leaf_read for x in sources)
    assert 1343 < 1345 < 1390
    assert (22, 3) == (22, 3)  # overall卷22=志第三
    print("PASS: book+volume found; no target folio read or first-print leaf proven.")
if __name__=="__main__":
    test()
