"""Regression and counterexample coverage for XVAL-011-A29-EXT-4.5."""
import json
from fractions import Fraction as F
from itertools import combinations
import unittest

import xval011_a29_ext4_5 as a


class TestMansionReading(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = json.loads((a.DATA/'registry.json').read_text(encoding='utf-8'))['D']
        cls.m = a.sex(cls.d['primary_mean'])
        cls.width = a.build_widths(cls.m)
        cls.aa = a.quarters(a.build_widths(F(47435)))
        cls.bb = a.quarters(a.old_widths())

    def test_grammar_digest(self):
        self.assertEqual(a.freeze(), a.FROZEN)

    def test_remainder_congruence(self):
        self.assertEqual(60*a.sex(self.d['extra']) % 3, 2)
        self.assertEqual((a.sex(self.d['sum'])-27*a.sex(self.d['ordinary']))*60,1)

    def test_corrupt_minute_cannot_be_hidden(self):
        shown = self.d['variant']['short_in_prose']
        self.assertEqual(a.sex(self.d['short'])-a.sex(shown),2160)

    def test_complement_not_rounding_invariant(self):
        t = (a.ARC-27*self.m)*60
        self.assertEqual(a.rt(t,'N'),915514)
        self.assertEqual(60*a.ARC-a.rt(27*self.m*60,'D'),915515)

    def test_alternate_mean(self):
        m = a.sex(self.d['prose_mean'])
        self.assertEqual(a.rt((a.ARC-27*m)*60,'N'),915515)
        self.assertNotEqual(m,self.m)

    def test_window_inverse(self):
        x = self.width[0]
        slot, part, sign, used, left = a.time_status(x,self.width,self.m)
        self.assertEqual((slot,part,sign,used,left),(2,1,0,0,30))

    def test_sign_vs_quarter(self):
        i = a.time_status(F(115*3600),self.width,self.m)
        j = a.time_status(F(115*3600),[F(48000)]*27,self.m)
        self.assertEqual(i[:3],(10,1,3))
        self.assertEqual(j[:3],(9,3,3))

    def test_112_refinement(self):
        split = a.inter_sign_recovery(self.width)
        self.assertEqual(split,[11,18,27,38,46,54,63,74,82,93,104])
        self.assertEqual(a.inter_sign_recovery([F(48000)]*27), [])

    def test_exact_sign_boundary(self):
        for i in range(1,12):
            m = i*a.SIGN
            self.assertEqual(a.time_status(m,self.width,self.m)[2],i)
            self.assertEqual(a.time_status(m-F(1,1000000),self.width,self.m)[2],i-1)

    def test_domain(self):
        for x,rate in [(-1,1),(a.ARC,1),(0,0),(0,-1)]:
            with self.assertRaises(ValueError):
                a.time_status(x,self.width,rate)

    def test_magha_control(self):
        lead = 120*3600-sum(self.width[:9])
        self.assertTrue(8*3600+3 < lead < 8*3600+4)
        self.assertEqual(sum(a.build_widths(F(48000))[:9]),408000)

    def test_slot22(self):
        self.assertEqual(self.width[21],a.ARC-27*self.m)
        self.assertEqual(a.time_status(sum(self.width[:21]),self.width,self.m)[:2],(22,1))

    def test_first_mismatch_and_half_second(self):
        self.assertEqual([x//1 for x in self.aa[::4]],self.bb[::4])
        self.assertEqual((self.aa[9]//1,self.bb[9]//1),(83011,83010))
        self.assertEqual((self.aa[10],self.bb[10]),(94870,F(189739,2)))

    def test_exhaustive_hitting_set_crosscheck(self):
        keys = [i for i in range(112) if i % 4]
        def marks(z,m):
            return tuple(a.rt(t,m) for t in z)
        A = [marks(self.aa,m) for m in 'DNUE']
        B = [marks(self.bb,m) for m in 'DNUE']
        # Group identical tests by a 16-bit disagreement mask. Count exact k-tuples.
        masks = a.Counter(sum(1 << (4*p+q) for p in range(4) for q in range(4)
                              if A[p][i]!=B[q][i]) for i in keys)
        def group_count(k):
            n = 0
            for ms in combinations(masks,k):
                cover, ways = 0, 1
                for m in ms:
                    cover |= m
                    ways *= masks[m]
                if cover == 65535:
                    n += ways
            return n
        self.assertEqual([group_count(k) for k in range(1,5)], [0,0,0,62208])
        self.assertEqual(a.minimal_points(A,B,keys)['minimum'],(4,62208,(1,3,7,11)))

    def test_arabic_quarter_prediction(self):
        p = a.arabic_probe()
        self.assertEqual(len(p['split_differences']),40)
        self.assertEqual([p['first'], p['first_show']], [[7],[81000,81002]])

    def test_yuga_residual(self):
        v = json.loads((a.DATA/'registry.json').read_text(encoding='utf-8'))['V']
        r = a.vatesvara(v)
        self.assertEqual((r['literal_extra'], r['ratio_extra']),(15258,15255))
        self.assertEqual(F(r['exact_extra']),a.ARC-27*F(r['mean_arcsec']))


if __name__ == '__main__':
    unittest.main()