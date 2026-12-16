#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MFP-v2.0 primitive audit for XVAL-011-A27. Standard library only."""
from collections import Counter

def sexagenary_pair(k):
    return (k % 10, k % 12)

def sexagenary_inverse(g, b):
    if not (0 <= g < 10 and 0 <= b < 12 and g % 2 == b % 2):
        raise ValueError("not a legal same-parity stem-branch pair")
    t = (5 * ((b - g) // 2)) % 6
    return (g + 10 * t) % 60

TEN_GODS = {
    0: ("比肩", "劫财"),
    1: ("食神", "伤官"),  # day master generates the other stem
    4: ("偏印", "正印"),  # the other stem generates the day master
    2: ("偏财", "正财"),  # day master controls the other stem
    3: ("七杀", "正官"),  # the other stem controls the day master
}

def ten_god(day_stem, other_stem):
    delta = ((other_stem % 5) - (day_stem % 5)) % 5
    polarity_diff = (other_stem - day_stem) % 2
    return TEN_GODS[delta][polarity_diff]

def quantize_angle(angle, bins, origin=0.0):
    x = (angle - origin) % 360.0
    return int(x / (360.0 / bins)) % bins

def main():
    # Z60 -> legal subset of Z10 x Z12
    image = {sexagenary_pair(k) for k in range(60)}
    legal = {(g, b) for g in range(10) for b in range(12) if g % 2 == b % 2}
    assert len(image) == 60
    assert image == legal
    assert all(sexagenary_inverse(g, b) == k
               for k in range(60)
               for g, b in [sexagenary_pair(k)])

    # Ten-god decomposition: 5 phase relations x 2 polarity relations.
    for day in range(10):
        row = [ten_god(day, other) for other in range(10)]
        assert len(set(row)) == 10, (day, row)
    all_ten_gods = {ten_god(day, other) for day in range(10) for other in range(10)}
    assert all_ten_gods == {name for pair in TEN_GODS.values() for name in pair}

    # NaYin pairing layer only: do not force the 30-element attribute table to mod 5.
    pair_codes = [k // 2 for k in range(60)]
    pair_hist = Counter(pair_codes)
    assert len(pair_hist) == 30
    assert set(pair_hist.values()) == {2}

    # Ideal equal-angle quantizers; real event times need ephemeris root solving.
    expected_bins = {7:7, 9:9, 10:10, 12:12, 15:15, 24:24, 27:27, 28:28, 30:30, 60:60}
    for bins, expected in expected_bins.items():
        values = {quantize_angle(i * 360.0 / (bins * 10), bins)
                  for i in range(bins * 10)}
        assert len(values) == expected, (bins, values)

    # Specific ideal angular divisions.
    tithi_counts = Counter(quantize_angle(i * 0.1, 30) for i in range(3600))
    karana_counts = Counter(quantize_angle(i * 0.1, 60) for i in range(3600))
    assert len(tithi_counts) == 30 and len(karana_counts) == 60
    assert set(tithi_counts.values()) == {120}
    assert set(karana_counts.values()) == {60}

    print({
        "status": "PASS",
        "sexagenary_legal_states": len(image),
        "sexagenary_full_product_states": 120,
        "ten_gods_rows": 10,
        "ten_gods_each_row_unique": True,
        "nayin_pair_categories": len(pair_hist),
        "nayin_pair_fiber_size": 2,
        "ideal_quantizers": expected_bins,
        "tithi_bins": len(tithi_counts),
        "karana_bins": len(karana_counts),
        "shensha_full_truth_tables": "NOT_YET_ENUMERATED",
        "real_ephemeris": "NOT_RUN",
        "historical_transmission": "SUSPENDED"
    })

if __name__ == "__main__":
    main()
