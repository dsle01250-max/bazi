#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Canonical mapping for the 15 exact-Blob duplicate chapter paths in 开元占经.

The source files remain intact: Git stores each shared Blob once. Consumers that
measure unique source content should exclude alias filenames and normalize cited
chapter numbers through this mapping.
"""
from pathlib import Path

KAIYUAN_ALIAS_TO_CANONICAL = {
    "ch584.txt": "ch583.txt",
    "ch1113.txt": "ch1112.txt",
    "ch1257.txt": "ch1256.txt",
    "ch1666.txt": "ch1656.txt",
    "ch1667.txt": "ch1657.txt",
    "ch1668.txt": "ch1658.txt",
    "ch1669.txt": "ch1659.txt",
    "ch1670.txt": "ch1660.txt",
    "ch1671.txt": "ch1661.txt",
    "ch1672.txt": "ch1662.txt",
    "ch1673.txt": "ch1663.txt",
    "ch1674.txt": "ch1664.txt",
    "ch1675.txt": "ch1665.txt",
    "ch2044.txt": "ch2043.txt",
    "ch2202.txt": "ch2201.txt",
}
KAIYUAN_ALIAS_TO_CANONICAL_NUMBER = {
    584: 583,
    1113: 1112,
    1257: 1256,
    1666: 1656,
    1667: 1657,
    1668: 1658,
    1669: 1659,
    1670: 1660,
    1671: 1661,
    1672: 1662,
    1673: 1663,
    1674: 1664,
    1675: 1665,
    2044: 2043,
    2202: 2201,
}
KAIYUAN_ALIAS_FILENAMES = frozenset(KAIYUAN_ALIAS_TO_CANONICAL)


def is_kaiyuan_alias_filename(value):
    """Return True only for one of the 15 later-numbered duplicate filenames."""
    return Path(str(value)).name in KAIYUAN_ALIAS_FILENAMES


def canonical_chapter_number(number):
    """Map an alias chapter number to its canonical number; leave others unchanged."""
    value = int(number)
    return KAIYUAN_ALIAS_TO_CANONICAL_NUMBER.get(value, value)
