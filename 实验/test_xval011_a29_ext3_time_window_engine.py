#!/usr/bin/env python3
import math
import unittest
from xval011_a29_ext3_time_window_engine import (
    Constraint, bisect_root, scan_roots, merge_intervals,
    intersect_intervals, subtract_intervals, feasible_windows,
    pairwise_window_metrics,
)

class TestA29Ext3(unittest.TestCase):
    def test_bisection(self):
        self.assertAlmostEqual(bisect_root(lambda x:x*x-4,0,3),2,places=7)

    def test_scan_two_roots(self):
        roots=scan_roots(lambda x:(x-2)*(x-5),0,7,0.25)
        self.assertEqual(len(roots),2)
        self.assertAlmostEqual(roots[0],2,places=6)
        self.assertAlmostEqual(roots[1],5,places=6)

    def test_merge(self):
        self.assertEqual(merge_intervals([(0,1),(1,2),(4,5)]),[(0,2),(4,5)])

    def test_intersection_and_difference(self):
        self.assertEqual(intersect_intervals([(0,4)],[(2,6)]),[(2,4)])
        self.assertEqual(subtract_intervals([(0,6)],[(2,4)]),[(0,2),(4,6)])

    def test_constraint_windows(self):
        c=Constraint("window",lambda t:(t-2)*(5-t),"ge")
        got=feasible_windows([c],0,7,0.1)
        self.assertEqual(len(got),1)
        self.assertAlmostEqual(got[0][0],2,places=6)
        self.assertAlmostEqual(got[0][1],5,places=6)

    def test_multiple_constraints(self):
        a=Constraint("a",lambda t:t-1,"ge")
        b=Constraint("b",lambda t:4-t,"ge")
        got=feasible_windows([a,b],0,6,0.1)
        self.assertAlmostEqual(got[0][0],1,places=6)
        self.assertAlmostEqual(got[0][1],4,places=6)

    def test_pairwise_metrics(self):
        m=pairwise_window_metrics({"A":[(0,4)],"B":[(2,6)]})["A__B"]
        self.assertEqual(m["intersection_duration"],2)
        self.assertEqual(m["left_only_duration"],2)
        self.assertEqual(m["right_only_duration"],2)

    def test_invalid_scan(self):
        with self.assertRaises(ValueError):
            scan_roots(lambda x:x,1,0,0.1)

if __name__=="__main__": unittest.main()
