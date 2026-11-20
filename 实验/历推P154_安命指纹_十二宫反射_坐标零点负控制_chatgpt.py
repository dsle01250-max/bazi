#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P154/E1: operator identifiability and zodiac frame-offset controls.
Run: python3 实验/历推P154_安命指纹_十二宫反射_坐标零点负控制_chatgpt.py
Pure formal arithmetic; no historical birth charts, ephemeris or E3 claims.
"""
from __future__ import annotations
import unittest

MOD = 12
def q(x: int) -> int: return x % MOD

def B(m:int,h:int)->int: return q(4-m-h)
def Z(m:int,h:int)->int: return q(m+1-h)
def S(m:int,h:int)->int: return q(m+1+h)
def U_fixed(m:int,h:int)->int: return q(6+3-h) # s=6, NOT a measured Sun
def U_linked(m:int,h:int)->int: return q((1-m)+3-h) # ARTIFICIAL bridge
OPERATORS={"B":B,"Z":Z,"S":S,"U_fixed":U_fixed,"U_linked":U_linked}

def differences(fun):
    # Three independent symbolic inputs: (m,h), (m+1,h), (m,h+1).
    m,h=3,7
    dm=q(fun(m+1,h)-fun(m,h))
    dh=q(fun(m,h+1)-fun(m,h))
    return tuple(x-12 if x>6 else x for x in (dm,dh))

def full_dihedral_matches(f,g):
    # All 24 global transformations: y = epsilon*x + c (mod12).
    found=[]
    for epsilon in (1,-1):
        for c in range(12):
            if all(f(m,h)==q(epsilon*g(m,h)+c)
                   for m in range(12) for h in range(12)):
                found.append((epsilon,c))
    return found

def frame_counts(shift_degrees:int):
    """Illustrative toy zodiac. A is specified, not estimated from history."""
    if type(shift_degrees) is not int or not 0 <= shift_degrees <= 30:
        raise ValueError("illustrative integer offset 0..30 only")
    counts={r:0 for r in range(12)}
    for angle in range(360):
        tropical=angle//30
        sidereal=((angle-shift_degrees)%360)//30
        counts[(sidereal-tropical)%12]+=1
    return counts

class P154Tests(unittest.TestCase):
    def test_same_input_parity_144(self):
        cells=[(m,h) for m in range(12) for h in range(12)]
        self.assertEqual(len(cells),144)
        self.assertTrue(all(q(B(m,h)+S(m,h))==5 for m,h in cells))
        self.assertEqual(sum(B(m,h)==Z(m,h) for m,h in cells),0)
        self.assertEqual(sum(B(m,h)==S(m,h) for m,h in cells),0)
    def test_directional_fingerprints(self):
        self.assertEqual({k:differences(v) for k,v in OPERATORS.items()},
            {"B":(-1,-1),"Z":(1,-1),"S":(1,1),
             "U_fixed":(0,-1),"U_linked":(-1,-1)})
    def test_b_and_s_are_mirror_not_same_label(self):
        self.assertEqual(full_dihedral_matches(B,S),[(-1,5)])
        self.assertNotEqual(B(3,7),S(3,7))
    def test_b_and_z_no_global_rotation_or_reflection(self):
        self.assertEqual(full_dihedral_matches(B,Z),[])
    def test_linked_sun_is_manufactured_identity(self):
        self.assertEqual(full_dihedral_matches(B,U_linked),[(1,0)])
        self.assertEqual(full_dihedral_matches(B,U_fixed),[])
    def test_one_sample_free_offset_nonidentification(self):
        m,h=3,7
        for f in OPERATORS.values():
            for g in OPERATORS.values():
                c=q(f(m,h)-g(m,h))
                self.assertEqual(f(m,h),q(g(m,h)+c))
    def test_frame_discrete_24_degree_example(self):
        vals=frame_counts(24)
        self.assertEqual(vals[0],72)   # same unrotated palace
        self.assertEqual(vals[11],288) # post-hoc one-palace rotation
        self.assertEqual(sum(vals.values()),360)
        self.assertEqual(frame_counts(15)[0],180)
        self.assertEqual(frame_counts(15)[11],180)
    def test_frame_no_silent_outside_parameters(self):
        for bad in (-1,31,24.5):
            with self.assertRaises(ValueError):frame_counts(bad)

if __name__=="__main__":
    unittest.main(verbosity=2)
