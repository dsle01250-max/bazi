#!/usr/bin/env python3
"""Reconstruct historical precession-rate parameters from transmitted calendar constants.

Sources:
- Old Tang Book, juan 34: Dayan tongfa/ceshi/qianshi/suicha.
- Song History, juan 84: Tongtian cefa/suifen/zhoutianfen.
- Yuan History, juan 52: Shoushi year length and precession discussion.

This script checks arithmetic and unit conversion only. It does not identify the
original 55-year anchor or the six historical measured winter-solstice anchors.
No third-party dependencies are required.
"""

from fractions import Fraction
import json

ANCIENT_CIRCLE = Fraction(1461, 4)  # 365.25 ancient degrees per revolution


def reconstruct_from_year_lengths(
    sidereal_year_days: Fraction,
    tropical_year_days: Fraction,
) -> tuple[Fraction, Fraction]:
    """Return annual shift in ancient degrees and years per ancient degree."""
    delta_days = sidereal_year_days - tropical_year_days
    annual_shift = delta_days / tropical_year_days * ANCIENT_CIRCLE
    return annual_shift, 1 / annual_shift


def as_float(value: Fraction) -> float:
    return float(value)


def main() -> None:
    # Dayan: Old Tang Book, juan 34.
    # "Tai" is treated as 3/4 in the traditional fractional notation.
    dayan_tongfa = Fraction(3040)
    dayan_ceshi = Fraction(1110343)
    dayan_qianshi = Fraction(1110379 * 4 + 3, 4)

    dayan_tropical = dayan_ceshi / dayan_tongfa
    dayan_sidereal = dayan_qianshi / dayan_tongfa
    dayan_delta_days = dayan_sidereal - dayan_tropical
    dayan_shift, dayan_period_normalized = reconstruct_from_year_lengths(
        dayan_sidereal, dayan_tropical
    )
    dayan_period_direct = dayan_tongfa / (dayan_qianshi - dayan_ceshi)

    # Tongtian: Song History, juan 84.
    tongtian_cefa = Fraction(12000)
    tongtian_suifen = Fraction(4382910)
    tongtian_zhoutianfen = Fraction(4383090)

    tongtian_tropical = tongtian_suifen / tongtian_cefa
    tongtian_sidereal = tongtian_zhoutianfen / tongtian_cefa
    tongtian_delta_days = tongtian_sidereal - tongtian_tropical
    tongtian_shift, tongtian_period_normalized = reconstruct_from_year_lengths(
        tongtian_sidereal, tongtian_tropical
    )
    tongtian_period_direct = 1 / tongtian_delta_days

    # Shoushi: Yuan History, juan 52.
    shoushi_tropical = Fraction(3652425, 10000)
    shoushi_sidereal = Fraction(3652575, 10000)
    shoushi_delta_days = shoushi_sidereal - shoushi_tropical
    shoushi_shift, shoushi_period_normalized = reconstruct_from_year_lengths(
        shoushi_sidereal, shoushi_tropical
    )
    shoushi_period_direct = 1 / shoushi_delta_days

    # Only a conditional check: this assumes 55 is also years per ancient degree.
    midpoint_82_55 = Fraction(82 + 55, 2)

    # Regression assertions.
    assert Fraction(827, 10) < dayan_period_normalized < Fraction(828, 10)
    assert Fraction(827, 10) < dayan_period_direct < Fraction(828, 10)
    assert abs(float(dayan_period_direct - dayan_period_normalized)) < 0.01

    assert Fraction(666, 10) < tongtian_period_normalized < Fraction(667, 10)
    assert tongtian_period_direct == Fraction(200, 3)
    assert shoushi_period_direct == Fraction(200, 3)
    assert abs(float(tongtian_period_normalized - shoushi_period_normalized)) < 1e-9

    assert midpoint_82_55 == Fraction(137, 2)
    assert midpoint_82_55 != Fraction(200, 3)

    result = {
        "dayan": {
            "tropical_year_days": as_float(dayan_tropical),
            "sidereal_year_days": as_float(dayan_sidereal),
            "delta_days": as_float(dayan_delta_days),
            "annual_shift_ancient_degrees": as_float(dayan_shift),
            "period_direct_years_per_ancient_degree": as_float(dayan_period_direct),
            "period_normalized_years_per_ancient_degree": as_float(dayan_period_normalized),
            "historical_label": "82 years per degree (Yuan History, juan 52)",
        },
        "tongtian": {
            "tropical_year_days": as_float(tongtian_tropical),
            "sidereal_year_days": as_float(tongtian_sidereal),
            "delta_days": as_float(tongtian_delta_days),
            "annual_shift_ancient_degrees": as_float(tongtian_shift),
            "period_direct_years_per_ancient_degree": as_float(tongtian_period_direct),
            "period_normalized_years_per_ancient_degree": as_float(tongtian_period_normalized),
            "historical_label": "66 2/3 in later compendium; 67 rounded in Yuan History",
        },
        "shoushi": {
            "tropical_year_days": as_float(shoushi_tropical),
            "sidereal_year_days": as_float(shoushi_sidereal),
            "delta_days": as_float(shoushi_delta_days),
            "annual_shift_ancient_degrees": as_float(shoushi_shift),
            "period_direct_years_per_ancient_degree": as_float(shoushi_period_direct),
            "period_normalized_years_per_ancient_degree": as_float(shoushi_period_normalized),
        },
        "conditional_55_years_per_degree_test": {
            "simple_midpoint_82_55": as_float(midpoint_82_55),
            "tongtian_rate": as_float(tongtian_period_direct),
            "simple_midpoint_matches": False,
            "note": "55 is not independently reconstructed in this script.",
        },
        "assertions": "PASS",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
