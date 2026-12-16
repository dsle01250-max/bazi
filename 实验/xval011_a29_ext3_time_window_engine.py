#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A29-EXT-3: source-neutral event-time window engine.

This module does not calculate ephemerides. It accepts continuous state-margin
functions produced by a separately validated ephemeris adapter. All time values
must use one caller-declared monotone scale and unit.
"""
from dataclasses import dataclass
from typing import Callable, Iterable, Sequence

Scalar = Callable[[float], float]
Predicate = Callable[[float], bool]
Interval = tuple[float, float]


@dataclass(frozen=True)
class Constraint:
    rule_id: str
    margin: Scalar
    relation: str = "ge"  # ge: margin >= 0; le: margin <= 0
    hard: bool = True

    def accepts(self, t: float, eps: float = 1e-10) -> bool:
        v = self.margin(t)
        return v >= -eps if self.relation == "ge" else v <= eps


def bisect_root(fn: Scalar, a: float, b: float, *, tol: float = 1e-9,
                max_iter: int = 100) -> float:
    fa, fb = fn(a), fn(b)
    if abs(fa) <= tol: return a
    if abs(fb) <= tol: return b
    if fa * fb > 0:
        raise ValueError("root is not bracketed")
    for _ in range(max_iter):
        m = (a + b) / 2.0
        fm = fn(m)
        if abs(fm) <= tol or b - a <= tol: return m
        if fa * fm <= 0:
            b, fb = m, fm
        else:
            a, fa = m, fm
    return (a + b) / 2.0


def scan_roots(fn: Scalar, start: float, end: float, step: float,
               *, value_tol: float = 1e-10, time_tol: float = 1e-8) -> list[float]:
    """Find sign-changing roots on a uniform scan; tangencies need explicit extrema."""
    if not (end > start and step > 0):
        raise ValueError("require end > start and step > 0")
    n = max(1, int((end - start) // step))
    xs = [start + i * step for i in range(n + 1)]
    if xs[-1] < end: xs.append(end)
    ys = [fn(x) for x in xs]
    roots = []
    for i in range(len(xs) - 1):
        a, b, fa, fb = xs[i], xs[i+1], ys[i], ys[i+1]
        if abs(fa) <= value_tol: roots.append(a)
        if fa * fb < 0:
            roots.append(bisect_root(fn, a, b, tol=time_tol))
    if abs(ys[-1]) <= value_tol: roots.append(xs[-1])
    roots.sort()
    unique = []
    for x in roots:
        if not unique or abs(x - unique[-1]) > time_tol * 4:
            unique.append(x)
    return unique


def merge_intervals(intervals: Iterable[Interval], tol: float = 1e-9) -> list[Interval]:
    items = sorted((float(a), float(b)) for a, b in intervals if b >= a)
    out: list[list[float]] = []
    for a, b in items:
        if not out or a > out[-1][1] + tol:
            out.append([a, b])
        else:
            out[-1][1] = max(out[-1][1], b)
    return [(a, b) for a, b in out]


def intersect_intervals(left: Sequence[Interval], right: Sequence[Interval]) -> list[Interval]:
    a, b = merge_intervals(left), merge_intervals(right)
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        lo, hi = max(a[i][0], b[j][0]), min(a[i][1], b[j][1])
        if lo <= hi: out.append((lo, hi))
        if a[i][1] < b[j][1]: i += 1
        else: j += 1
    return merge_intervals(out)


def subtract_intervals(base: Sequence[Interval], veto: Sequence[Interval]) -> list[Interval]:
    current = merge_intervals(base)
    for va, vb in merge_intervals(veto):
        nxt = []
        for a, b in current:
            if vb <= a or va >= b:
                nxt.append((a, b)); continue
            if va > a: nxt.append((a, min(va, b)))
            if vb < b: nxt.append((max(vb, a), b))
        current = nxt
    return current


def feasible_windows(constraints: Sequence[Constraint], start: float, end: float,
                     step: float) -> list[Interval]:
    """Partition at every detected boundary, then evaluate the open cells."""
    if not constraints: return [(start, end)]
    cuts = {start, end}
    for c in constraints:
        cuts.update(scan_roots(c.margin, start, end, step))
    xs = sorted(cuts)
    out = []
    for a, b in zip(xs, xs[1:]):
        mid = (a + b) / 2.0
        if all(c.accepts(mid) for c in constraints):
            out.append((a, b))
    # Include isolated exact boundary points only if every rule accepts there.
    for x in xs:
        if all(c.accepts(x) for c in constraints):
            out.append((x, x))
    return merge_intervals(out)


def classify_boundary(rule_id: str, t: float, before: bool, after: bool) -> dict:
    return {"rule_id": rule_id, "time": t,
            "transition": "ENTER" if not before and after else
                          "EXIT" if before and not after else "TANGENCY_OR_NO_CHANGE"}


def pairwise_window_metrics(windows: dict[str, Sequence[Interval]]) -> dict:
    names = sorted(windows)
    out = {}
    for i, left in enumerate(names):
        for right in names[i+1:]:
            a, b = merge_intervals(windows[left]), merge_intervals(windows[right])
            inter = intersect_intervals(a, b)
            out[f"{left}__{right}"] = {
                "left_duration": sum(y-x for x,y in a),
                "right_duration": sum(y-x for x,y in b),
                "intersection_duration": sum(y-x for x,y in inter),
                "left_only_duration": sum(y-x for x,y in subtract_intervals(a,b)),
                "right_only_duration": sum(y-x for x,y in subtract_intervals(b,a)),
                "intersection": inter,
            }
    return out
