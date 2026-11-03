#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ten-mean-tithi day-boundary test for the Jiuzhi 429/169 parses.

Local apparent-solar-time values are inputs from the prior 657
Moshier/Meeus diagnostic, not recomputed here. This script uses exact
rational arithmetic to test midnight-boundary counts over ten equal
mean tithis. The conclusion is conditional on the midnight-day model.
"""
from __future__ import annotations
from fractions import Fraction
import json

TITHI_DAYS = Fraction(692, 703)
N_TITHI = 10
ELAPSED_DAYS = N_TITHI * TITHI_DAYS
MIDNIGHT_THRESHOLD = 10 - ELAPSED_DAYS

# Seconds after local apparent-solar midnight, hundredths of a second.
EPOCH_PHASES = {
    "Alexandria_mean_conjunction": Fraction(5497291, 100),  # 15:16:12.91
    "Alexandria_true_conjunction": Fraction(8168794, 100),  # 22:41:27.94
    "ChangAn_mean_conjunction": Fraction(7393691, 100),     # 20:32:16.91
    "ChangAn_true_conjunction": Fraction(1425194, 100),     # next local day 03:57:31.94
}
DISPLAY_TIMES = {
    "Alexandria_mean_conjunction": "15:16:12.91",
    "Alexandria_true_conjunction": "22:41:27.94",
    "ChangAn_mean_conjunction": "20:32:16.91",
    "ChangAn_true_conjunction": "03:57:31.94",
}


def boundary_count(phase_seconds: Fraction) -> int:
    total = phase_seconds / 86400 + ELAPSED_DAYS
    return total.numerator // total.denominator


def seconds_to_hms(seconds: Fraction) -> str:
    whole = seconds.numerator // seconds.denominator
    h, rem = divmod(whole, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def run() -> dict:
    q169, r169 = divmod(11 * N_TITHI + 169, 703)
    q598, r598 = divmod(11 * N_TITHI + 429 + 169, 703)
    assert ELAPSED_DAYS == Fraction(6920, 703)
    assert MIDNIGHT_THRESHOLD == Fraction(110, 703)
    assert (q169, r169) == (0, 279)
    assert (q598, r598) == (1, 5)

    rows = {}
    for name, seconds in EPOCH_PHASES.items():
        crossed = boundary_count(seconds)
        margin = seconds - MIDNIGHT_THRESHOLD * 86400
        rows[name] = {
            "local_apparent_time": DISPLAY_TIMES[name],
            "midnight_boundaries_crossed": crossed,
            "omitted_tithis_in_10_interval": N_TITHI - crossed,
            "margin_after_threshold_seconds": float(margin),
            "margin_hms": seconds_to_hms(margin),
        }
        assert crossed == 10
        assert rows[name]["omitted_tithis_in_10_interval"] == 0

    changan_margin = EPOCH_PHASES["ChangAn_true_conjunction"] - MIDNIGHT_THRESHOLD * 86400
    assert changan_margin == Fraction(25755691, 35150)
    assert changan_margin > 0

    return {
        "mean_tithi_days": str(TITHI_DAYS),
        "ten_tithi_elapsed_days": str(ELAPSED_DAYS),
        "ten_tithi_elapsed_days_decimal": float(ELAPSED_DAYS),
        "minimum_phase_for_ten_midnights": str(MIDNIGHT_THRESHOLD),
        "threshold_time": seconds_to_hms(MIDNIGHT_THRESHOLD * 86400),
        "candidate_omitted_day_counts": {
            "169_effective_quotient": {"q": q169, "r": r169},
            "429_plus_169_literal_numerator": {"q": q598, "r": r598},
        },
        "epoch_phase_tests": rows,
        "conclusion": (
            "Conditional on a local-midnight day boundary and the listed epoch times, "
            "ten mean tithis cross ten midnights (zero omitted tithis). This supports "
            "the 169-effective quotient and contradicts the literal +429+169 numerator "
            "parse, which predicts one omitted tithi by N=10. The placement of 429 "
            "remains unresolved; a common-register-origin/difference term is preferred, "
            "not proven."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
    print("PASS")
