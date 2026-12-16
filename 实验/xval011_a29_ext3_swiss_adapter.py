#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Explicit Swiss Ephemeris Moshier adapter for A29 continuous election windows."""
from __future__ import annotations

from typing import Callable
import swisseph as swe

from xval011_a29_ext3_time_window_engine import (
    CoordinateContract, StateRequest, TimeAxis, aspect_margin, circular_delta,
    circular_distance,
)

UT1_JD = TimeAxis("UT1", "day", "JD")
BODY_IDS = {
    "Sun": swe.SUN, "Moon": swe.MOON, "Mercury": swe.MERCURY,
    "Venus": swe.VENUS, "Mars": swe.MARS, "Jupiter": swe.JUPITER,
    "Saturn": swe.SATURN, "Uranus": swe.URANUS, "Neptune": swe.NEPTUNE,
    "Pluto": swe.PLUTO, "MeanNode": swe.MEAN_NODE, "TrueNode": swe.TRUE_NODE,
}
QUANTITIES = {
    "ecliptic_longitude": 0, "ecliptic_latitude": 1,
    "distance_au": 2, "longitude_speed": 3,
}


class SwissMoshierProvider:
    provider_id = "pyswisseph-2.10.3.2 / Moshier"

    def evaluate_with_flags(self, t: float, request: StateRequest) -> tuple[float, int]:
        if request.time_axis != UT1_JD:
            raise ValueError("SwissMoshierProvider requires UT1 Julian Date input")
        c = request.coordinates
        if c.source != "Swiss Ephemeris Moshier":
            raise ValueError("coordinate source must explicitly be Swiss Ephemeris Moshier")
        if c.center != "GEOCENTRIC" or c.frame != "TRUE_ECLIPTIC_OF_DATE":
            raise ValueError("this adapter supports geocentric true ecliptic of date only")
        if c.zodiac == "SIDEREAL":
            if c.ayanamsa != "Lahiri":
                raise ValueError("this adapter currently supports only explicit Lahiri sidereal mode")
            swe.set_sid_mode(swe.SIDM_LAHIRI, 0, 0)
            flags = swe.FLG_MOSEPH | swe.FLG_SPEED | swe.FLG_SIDEREAL
        elif c.zodiac == "TROPICAL" and c.ayanamsa is None:
            flags = swe.FLG_MOSEPH | swe.FLG_SPEED
        else:
            raise ValueError("unsupported zodiac/ayanamsa contract")
        try:
            body_id = BODY_IDS[request.body]
            component = QUANTITIES[request.quantity]
        except KeyError as exc:
            raise ValueError(f"unsupported body or state quantity: {exc.args[0]}") from exc
        values, returned_flags = swe.calc_ut(float(t), body_id, flags)
        if not (returned_flags & swe.FLG_MOSEPH):
            raise RuntimeError("Swiss Ephemeris did not return the requested Moshier source")
        return float(values[component]), int(returned_flags)

    def evaluate(self, t: float, request: StateRequest) -> float:
        return self.evaluate_with_flags(t, request)[0]


def longitude_request(body: str, coordinates: CoordinateContract) -> StateRequest:
    return StateRequest(body, "ecliptic_longitude", UT1_JD, coordinates)


def moon_sun_elongation(
    provider: SwissMoshierProvider, t: float, coordinates: CoordinateContract
) -> float:
    moon = provider.evaluate(t, longitude_request("Moon", coordinates))
    sun = provider.evaluate(t, longitude_request("Sun", coordinates))
    return (moon - sun) % 360.0


def unwrapped_moon_sun_elongation(
    provider: SwissMoshierProvider, anchor_jd: float, coordinates: CoordinateContract
) -> Callable[[float], float]:
    """Local continuous lift; valid only while the path stays within 180° of anchor."""
    anchor = moon_sun_elongation(provider, anchor_jd, coordinates)

    def lifted(t: float) -> float:
        return anchor + circular_delta(moon_sun_elongation(provider, t, coordinates), anchor)

    return lifted


def moon_planet_aspect_margin(
    provider: SwissMoshierProvider,
    t: float,
    coordinates: CoordinateContract,
    planet: str,
    exact_angles: tuple[float, ...],
    orb_deg: float,
) -> float:
    moon = provider.evaluate(t, longitude_request("Moon", coordinates))
    other = provider.evaluate(t, longitude_request(planet, coordinates))
    return aspect_margin((moon - other) % 360.0, exact_angles, orb_deg)


def lunar_half_phase_margin(
    provider: SwissMoshierProvider,
    t: float,
    coordinates: CoordinateContract,
    half: str,
) -> float:
    elongation = moon_sun_elongation(provider, t, coordinates)
    if half == "waxing":
        return 90.0 - circular_distance(elongation, 90.0)
    if half == "waning":
        return 90.0 - circular_distance(elongation, 270.0)
    raise ValueError("half must be 'waxing' or 'waning'")


def tithi_margin_function(
    unwrapped_elongation: Callable[[float], float], tithi_slot_zero_based: int
) -> Callable[[float], float]:
    lower = 12.0 * tithi_slot_zero_based
    upper = lower + 12.0
    return lambda t: min(unwrapped_elongation(t) - lower, upper - unwrapped_elongation(t))
