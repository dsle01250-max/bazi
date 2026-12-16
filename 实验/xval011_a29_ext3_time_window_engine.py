#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A29-EXT-3.1: typed, source-neutral continuous election-window engine.

This module does not calculate ephemerides. It operates on caller-supplied
continuous state-margin functions and refuses to compare windows whose time
axes differ. Root scanning is resolution-bounded, not a proof of completeness.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import ceil, isfinite
from typing import Callable, Iterable, Protocol, Sequence

Scalar = Callable[[float], float]
IntervalLike = "Interval | tuple[float, float]"


@dataclass(frozen=True)
class TimeAxis:
    """Explicit monotone independent-variable contract; no implicit conversion."""
    scale: str
    unit: str
    origin: str

    def __post_init__(self) -> None:
        if self.scale not in {"UT1", "UTC", "TAI", "TT", "TDB"}:
            raise ValueError(f"unsupported or non-monotone time scale: {self.scale}")
        if self.unit not in {"day", "second"}:
            raise ValueError(f"unsupported time unit: {self.unit}")
        if not self.origin.strip():
            raise ValueError("time origin must be explicit")


@dataclass(frozen=True)
class ObserverSite:
    latitude_deg: float
    longitude_deg_east: float
    elevation_m: float = 0.0

    def __post_init__(self) -> None:
        if not all(isfinite(v) for v in (
            self.latitude_deg, self.longitude_deg_east, self.elevation_m
        )):
            raise ValueError("observer coordinates must be finite")
        if not -90.0 <= self.latitude_deg <= 90.0:
            raise ValueError("latitude must be in [-90, 90]")
        if not -180.0 <= self.longitude_deg_east <= 180.0:
            raise ValueError("east-positive longitude must be in [-180, 180]")


@dataclass(frozen=True)
class CoordinateContract:
    center: str
    frame: str
    zodiac: str
    source: str
    observer: ObserverSite | None = None
    ayanamsa: str | None = None
    unit: str = "degree"

    def __post_init__(self) -> None:
        if self.center not in {"GEOCENTRIC", "TOPOCENTRIC", "HELIOCENTRIC", "BARYCENTRIC"}:
            raise ValueError(f"unknown coordinate center: {self.center}")
        if self.frame not in {
            "TRUE_ECLIPTIC_OF_DATE", "MEAN_ECLIPTIC_OF_DATE",
            "J2000_ECLIPTIC", "ICRS_EQUATORIAL", "TRUE_EQUATORIAL_OF_DATE"
        }:
            raise ValueError(f"unknown coordinate frame: {self.frame}")
        if self.zodiac not in {"TROPICAL", "SIDEREAL", "NONE"}:
            raise ValueError(f"unknown zodiac mode: {self.zodiac}")
        if self.unit != "degree":
            raise ValueError("the current state-margin engine requires degree units")
        if not self.source.strip():
            raise ValueError("ephemeris/source identifier must be explicit")
        if self.center == "TOPOCENTRIC" and self.observer is None:
            raise ValueError("topocentric coordinates require an observer site")
        if self.center != "TOPOCENTRIC" and self.observer is not None:
            raise ValueError("observer site must not be silently attached to non-topocentric coordinates")
        if self.zodiac == "SIDEREAL" and not self.ayanamsa:
            raise ValueError("sidereal coordinates require an explicit ayanamsa")
        if self.zodiac != "SIDEREAL" and self.ayanamsa is not None:
            raise ValueError("ayanamsa is only valid for sidereal coordinates")


@dataclass(frozen=True)
class StateRequest:
    body: str
    quantity: str
    time_axis: TimeAxis
    coordinates: CoordinateContract

    def __post_init__(self) -> None:
        if not self.body.strip() or not self.quantity.strip():
            raise ValueError("body and quantity must be explicit")


class EphemerisProvider(Protocol):
    """Adapter contract; a provider must not silently change the request basis."""
    provider_id: str

    def evaluate(self, t: float, request: StateRequest) -> float:
        ...


@dataclass(frozen=True)
class Interval:
    start: float
    end: float
    left_closed: bool = True
    right_closed: bool = True

    def __post_init__(self) -> None:
        if not isfinite(self.start) or not isfinite(self.end):
            raise ValueError("interval endpoints must be finite")
        if self.end < self.start:
            raise ValueError("interval end precedes start")
        if self.end == self.start and not (self.left_closed and self.right_closed):
            raise ValueError("a zero-width interval must be a closed singleton")

    @property
    def duration(self) -> float:
        return self.end - self.start

    def contains(self, x: float) -> bool:
        if x < self.start or x > self.end:
            return False
        if x == self.start and not self.left_closed:
            return False
        if x == self.end and not self.right_closed:
            return False
        return True


@dataclass(frozen=True)
class WindowSet:
    time_axis: TimeAxis
    intervals: tuple[Interval, ...]

    def __post_init__(self) -> None:
        object.__setattr__(self, "intervals", tuple(merge_intervals(self.intervals)))

    @property
    def duration(self) -> float:
        return sum(i.duration for i in self.intervals)


@dataclass(frozen=True)
class Constraint:
    rule_id: str
    margin: Scalar
    relation: str = "ge"
    hard: bool = True

    def __post_init__(self) -> None:
        if not self.rule_id.strip():
            raise ValueError("constraint rule_id must be explicit")
        if self.relation not in {"ge", "le"}:
            raise ValueError("relation must be 'ge' or 'le'")

    def accepts(self, t: float, eps: float = 1e-10) -> bool:
        value = self.margin(t)
        if not isfinite(value):
            raise ValueError(f"non-finite margin for {self.rule_id} at {t}")
        return value >= -eps if self.relation == "ge" else value <= eps


@dataclass(frozen=True)
class RootEvent:
    time: float
    kind: str
    residual: float


def bisect_root(
    fn: Scalar, a: float, b: float, *, tol: float = 1e-10, max_iter: int = 120
) -> float:
    if not (isfinite(a) and isfinite(b) and b >= a and tol > 0):
        raise ValueError("invalid bisection interval or tolerance")
    fa, fb = fn(a), fn(b)
    if not (isfinite(fa) and isfinite(fb)):
        raise ValueError("root function returned a non-finite endpoint")
    if abs(fa) <= tol:
        return a
    if abs(fb) <= tol:
        return b
    if not ((fa < 0 < fb) or (fb < 0 < fa)):
        raise ValueError("root is not bracketed")
    for _ in range(max_iter):
        mid = (a + b) / 2.0
        fm = fn(mid)
        if not isfinite(fm):
            raise ValueError("root function returned a non-finite value")
        if abs(fm) <= tol or b - a <= tol:
            return mid
        if (fa < 0 < fm) or (fm < 0 < fa):
            b, fb = mid, fm
        else:
            a, fa = mid, fm
    return (a + b) / 2.0


def _golden_min_abs(fn: Scalar, a: float, b: float, tol: float) -> tuple[float, float]:
    """Bounded minimization used to test a candidate even-multiplicity root."""
    ratio = (5.0 ** 0.5 - 1.0) / 2.0
    x1 = b - ratio * (b - a)
    x2 = a + ratio * (b - a)
    f1, f2 = abs(fn(x1)), abs(fn(x2))
    if not (isfinite(f1) and isfinite(f2)):
        raise ValueError("root function returned a non-finite interior value")
    for _ in range(160):
        if b - a <= tol:
            break
        if f1 <= f2:
            b, x2, f2 = x2, x1, f1
            x1 = b - ratio * (b - a)
            f1 = abs(fn(x1))
        else:
            a, x1, f1 = x1, x2, f2
            x2 = a + ratio * (b - a)
            f2 = abs(fn(x2))
    candidates = [(a, abs(fn(a))), (b, abs(fn(b))), (x1, f1), (x2, f2)]
    if any(not isfinite(v) for _, v in candidates):
        raise ValueError("root function returned a non-finite minimization value")
    return min(candidates, key=lambda p: p[1])


def _root_kind(
    fn: Scalar, t: float, start: float, end: float, step: float, time_tol: float
) -> str:
    if t <= start + time_tol or t >= end - time_tol:
        return "ENDPOINT"
    delta = min(step * 0.2, max(time_tol * 16.0, (end - start) * 1e-10))
    left = fn(max(start, t - delta))
    right = fn(min(end, t + delta))
    if not (isfinite(left) and isfinite(right)):
        raise ValueError("root function returned a non-finite near-root value")
    if (left < 0 < right) or (right < 0 < left):
        return "CROSSING"
    return "TANGENCY"


def scan_root_events(
    fn: Scalar,
    start: float,
    end: float,
    step: float,
    *,
    value_tol: float = 1e-10,
    time_tol: float = 1e-8,
) -> list[RootEvent]:
    """Find sign changes and near-zero tangencies.

    Tangencies are refined by minimizing |f| around sampled local minima.
    Completeness remains conditional on scan resolution: multiple unresolved
    extrema inside one neighborhood can still be missed.
    """
    if not all(isfinite(v) for v in (start, end, step, value_tol, time_tol)):
        raise ValueError("scan parameters must be finite")
    if not (end > start and step > 0 and value_tol >= 0 and time_tol > 0):
        raise ValueError("require end > start, step > 0, value_tol >= 0, time_tol > 0")

    n = max(1, ceil((end - start) / step))
    xs = [start + i * step for i in range(n)]
    xs.append(end)
    ys = [fn(x) for x in xs]
    if any(not isfinite(y) for y in ys):
        raise ValueError("root function returned a non-finite sample")
    if all(abs(y) <= value_tol for y in ys):
        raise ValueError(
            "all scan samples are near zero; identity and sampling aliasing are "
            "indistinguishable, so refine the scan or declare the identity upstream"
        )

    candidates: list[float] = []
    for x, y in zip(xs, ys):
        if abs(y) <= value_tol:
            candidates.append(x)

    for i in range(len(xs) - 1):
        fa, fb = ys[i], ys[i + 1]
        if (fa < 0 < fb) or (fb < 0 < fa):
            candidates.append(bisect_root(fn, xs[i], xs[i + 1], tol=time_tol))

    for i in range(1, len(xs) - 1):
        ai, al, ar = abs(ys[i]), abs(ys[i - 1]), abs(ys[i + 1])
        if ai <= al and ai <= ar and (ai < al or ai < ar):
            t_min, residual = _golden_min_abs(fn, xs[i - 1], xs[i + 1], time_tol)
            if residual <= value_tol:
                candidates.append(t_min)

    candidates.sort()
    unique: list[float] = []
    for t in candidates:
        if not unique or abs(t - unique[-1]) > time_tol * 4:
            unique.append(t)
        elif abs(fn(t)) < abs(fn(unique[-1])):
            unique[-1] = t

    return [
        RootEvent(t, _root_kind(fn, t, start, end, step, time_tol), abs(fn(t)))
        for t in unique
    ]


def scan_roots(fn: Scalar, start: float, end: float, step: float, **kwargs) -> list[float]:
    return [event.time for event in scan_root_events(fn, start, end, step, **kwargs)]


def _coerce_interval(item: IntervalLike) -> Interval:
    if isinstance(item, Interval):
        return item
    if len(item) != 2:
        raise ValueError("tuple intervals must contain exactly (start, end)")
    return Interval(float(item[0]), float(item[1]))


def merge_intervals(intervals: Iterable[IntervalLike]) -> list[Interval]:
    items = sorted(
        (_coerce_interval(i) for i in intervals),
        key=lambda i: (i.start, not i.left_closed, i.end, not i.right_closed),
    )
    out: list[Interval] = []
    for current in items:
        if not out:
            out.append(current)
            continue
        previous = out[-1]
        overlaps = current.start < previous.end
        touches_without_gap = (
            current.start == previous.end
            and (previous.right_closed or current.left_closed)
        )
        if not (overlaps or touches_without_gap):
            out.append(current)
            continue
        if current.end > previous.end:
            new_end, new_right_closed = current.end, current.right_closed
        elif current.end < previous.end:
            new_end, new_right_closed = previous.end, previous.right_closed
        else:
            new_end = previous.end
            new_right_closed = previous.right_closed or current.right_closed
        out[-1] = Interval(
            previous.start,
            new_end,
            previous.left_closed or (
                current.start == previous.start and current.left_closed
            ),
            new_right_closed,
        )
    return out


def intersect_intervals(
    left: Sequence[IntervalLike], right: Sequence[IntervalLike]
) -> list[Interval]:
    a, b = merge_intervals(left), merge_intervals(right)
    i = j = 0
    out: list[Interval] = []
    while i < len(a) and j < len(b):
        x, y = a[i], b[j]
        lo, hi = max(x.start, y.start), min(x.end, y.end)
        if lo <= hi:
            lc = x.contains(lo) and y.contains(lo)
            rc = x.contains(hi) and y.contains(hi)
            if lo < hi or (lc and rc):
                out.append(Interval(lo, hi, lc, rc))
        if x.end < y.end:
            i += 1
        elif y.end < x.end:
            j += 1
        else:
            i += 1
            j += 1
    return merge_intervals(out)


def subtract_intervals(
    base: Sequence[IntervalLike], veto: Sequence[IntervalLike]
) -> list[Interval]:
    current = merge_intervals(base)
    for cut in merge_intervals(veto):
        next_items: list[Interval] = []
        for original in current:
            overlap = intersect_intervals([original], [cut])
            if not overlap:
                next_items.append(original)
                continue
            hit = overlap[0]
            left_point_kept = original.contains(hit.start) and not cut.contains(hit.start)
            right_point_kept = original.contains(hit.end) and not cut.contains(hit.end)
            if original.start < hit.start or (
                original.start == hit.start and left_point_kept
            ):
                next_items.append(Interval(
                    original.start, hit.start, original.left_closed, left_point_kept
                ))
            if hit.end < original.end or (
                hit.end == original.end and right_point_kept
            ):
                next_items.append(Interval(
                    hit.end, original.end, right_point_kept, original.right_closed
                ))
        current = merge_intervals(next_items)
    return current


def feasible_windows(
    constraints: Sequence[Constraint],
    start: float,
    end: float,
    step: float,
    time_axis: TimeAxis,
    *,
    boundary_value_tol: float = 1e-7,
    time_tol: float = 1e-8,
) -> WindowSet:
    """Only hard constraints define feasibility; soft rules remain preferences."""
    if not (isfinite(start) and isfinite(end) and end > start):
        raise ValueError("require finite end > start")
    hard = [c for c in constraints if c.hard]
    if not hard:
        return WindowSet(time_axis, (Interval(start, end),))

    cuts = [start, end]
    for constraint in hard:
        cuts.extend(
            event.time for event in scan_root_events(
                constraint.margin, start, end, step, time_tol=time_tol
            )
        )
    cuts.sort()
    unique_cuts: list[float] = []
    for x in cuts:
        if not unique_cuts or abs(x - unique_cuts[-1]) > time_tol * 4:
            unique_cuts.append(x)

    def all_accepts(t: float, eps: float = 1e-10) -> bool:
        return all(c.accepts(t, eps=eps) for c in hard)

    result: list[Interval] = []
    for a, b in zip(unique_cuts, unique_cuts[1:]):
        if all_accepts((a + b) / 2.0):
            result.append(Interval(
                a, b,
                all_accepts(a, boundary_value_tol),
                all_accepts(b, boundary_value_tol),
            ))
    for x in unique_cuts:
        if all_accepts(x, boundary_value_tol):
            result.append(Interval(x, x, True, True))
    return WindowSet(time_axis, tuple(merge_intervals(result)))


def intersect_window_sets(left: WindowSet, right: WindowSet) -> WindowSet:
    if left.time_axis != right.time_axis:
        raise ValueError("cannot intersect different time axes; convert explicitly")
    return WindowSet(
        left.time_axis, tuple(intersect_intervals(left.intervals, right.intervals))
    )


def subtract_window_sets(base: WindowSet, veto: WindowSet) -> WindowSet:
    if base.time_axis != veto.time_axis:
        raise ValueError("cannot subtract different time axes; convert explicitly")
    return WindowSet(
        base.time_axis, tuple(subtract_intervals(base.intervals, veto.intervals))
    )


def pairwise_window_metrics(windows: dict[str, WindowSet]) -> dict:
    names = sorted(windows)
    axis = windows[names[0]].time_axis if names else None
    if any(windows[name].time_axis != axis for name in names):
        raise ValueError("all window sets must share an identical time axis")
    out = {}
    for i, left in enumerate(names):
        for right in names[i + 1:]:
            a, b = windows[left], windows[right]
            inter = intersect_window_sets(a, b)
            left_only = subtract_window_sets(a, b)
            right_only = subtract_window_sets(b, a)
            out[f"{left}__{right}"] = {
                "left_duration": a.duration,
                "right_duration": b.duration,
                "intersection_duration": inter.duration,
                "left_only_duration": left_only.duration,
                "right_only_duration": right_only.duration,
                "intersection": [
                    (x.start, x.end, x.left_closed, x.right_closed)
                    for x in inter.intervals
                ],
            }
    return {"time_axis": axis, "pairs": out}


def circular_delta(angle: float, target: float, period: float = 360.0) -> float:
    """Signed shortest difference in [-period/2, period/2)."""
    if not (isfinite(angle) and isfinite(target) and isfinite(period) and period > 0):
        raise ValueError("angles and positive period must be finite")
    return (angle - target + period / 2.0) % period - period / 2.0


def circular_distance(angle: float, target: float, period: float = 360.0) -> float:
    return abs(circular_delta(angle, target, period))


def unwrap_angles(values: Sequence[float], period: float = 360.0) -> list[float]:
    """Unwrap shortest increments; a half-period tie deterministically maps negative."""
    if not isfinite(period) or period <= 0:
        raise ValueError("period must be finite and positive")
    if not values:
        return []
    if any(not isfinite(v) for v in values):
        raise ValueError("angle samples must be finite")
    out = [float(values[0])]
    previous = float(values[0]) % period
    for value in values[1:]:
        wrapped = float(value) % period
        out.append(out[-1] + circular_delta(wrapped, previous, period))
        previous = wrapped
    return out


def aspect_margin(
    relative_angle: float, exact_angles: Sequence[float], orb_deg: float
) -> float:
    """Positive inside at least one aspect orb; negative outside all orbs."""
    if not exact_angles:
        raise ValueError("at least one exact aspect angle is required")
    if not isfinite(orb_deg) or not 0 <= orb_deg <= 180:
        raise ValueError("orb must be in [0, 180] degrees")
    return orb_deg - min(circular_distance(relative_angle, target) for target in exact_angles)
