"""Exact endpoint, cell, quantizer and coordinate controls for 4.6."""
import unittest
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from random import Random
import json

import xval011_a29_ext4_6 as e


@lru_cache
def suites():
    return e.unpack(e.inverse())


class InverseTest(unittest.TestCase):
    def test_source_geometry(self):
        e.check_inputs()
        self.assertEqual(e.P[3],(1,2,0))
        self.assertEqual(e.P[26],(0,-1,-1))
        self.assertEqual(e.LABEL[26],'26')
        self.assertEqual([e.BASE[i] for i in (1,3,26,27)],[47435,118587,1177412,1248565])

    def test_cells_signed_ties(self):
        for y,k in product(range(-3,4),e.MODES):
            lo,hi = e.cell(y,k)
            for j in range(-65,66):
                self.assertEqual(lo<=j<=hi,e.quant(y*60+j,60,k)==y)

    def test_all_survivors(self):
        vs = suites()
        self.assertEqual([len(vs[k]) for k in e.MODES],[60,60,11221,11151])
        self.assertEqual(len(set().union(*vs.values())),11514)
        for k,tt in vs.items():
            self.assertTrue(all(e.consistent(t,k) for t in tt))

    def test_grid_absences(self):
        rng = Random(460)
        # Independent forward test over whole l slices, including both closed ends.
        for k,vs in suites().items():
            keep = set(vs)
            for s,m in [(0,0),(-30,0),(30,0),(0,1),(-1,2),(0,18)]+[
                    (rng.randrange(-60,61),rng.randrange(-60,61)) for _ in range(20)]:
                for l in e.AXES:
                    self.assertEqual((s,m,l) in keep,e.consistent((s,m,l),k))

    def test_signed_families(self):
        self.assertEqual(suites()['D'],[(x,0,-x) for x in range(60)])
        self.assertEqual(suites()['U'],[(x,0,-x) for x in range(-59,1)])
        self.assertTrue(e.feasible((F(9999,10000),0,F(-9999,10000)),'D'))
        self.assertFalse(e.feasible((1,0,-1),'D'))
        self.assertFalse(e.feasible((F(1,2),0,F(-1,2)),'E'))

    def test_nearest_relaxation(self):
        v = e.hull()
        self.assertTrue(all(tuple(-x for x in t) in v for t in v))
        self.assertEqual(e.extrema(v)['m'],[['-3/10',False,False],['3/10',True,False]])
        self.assertEqual(e.extrema(v)['x'][1],['6/7',True,False])
        self.assertEqual(e.extrema(v)['l'][1],['5/8',False,False])

    def test_shifted_displays(self):
        bias = e.bias_range()
        self.assertEqual(bias['delta_limits_and_indices'],[
            ['-1/49',25,21,None],['1/51',20,22,['-13/34','-13/34',True,True]]])
        for k,shift in zip(e.MODES,[0,F(-1,2),F(-1,2),F(-1,4)]):
            xs = [F(v,e.K)+shift for v in e.forward(e.A)]
            self.assertEqual([e.quant(v.numerator,v.denominator,k) for v in xs],e.BASE)

    def test_minimal_exact_witness(self):
        iv,counts,hits = e.ratio_witnesses()
        self.assertEqual(counts,[0,0,0,660])
        self.assertIn([1,3,26,27],hits)
        self.assertEqual(iv,{'D':['0','0',True,True],'N':None,'E':None,'U':None})

    def test_ratio_projection(self):
        vals = [e.weigh(F(e.W[1]))[v] for v in e.TYPES]
        self.assertEqual(sum(vals),e.TURN)
        self.assertEqual(vals[3],F(142305,2))
        self.assertEqual(sum(map(int,vals)),e.TURN-6)
        self.assertEqual(e.WIDTH[3],71153)
        self.assertEqual(e.real_mean(e.sources())-47435,F(-1633355,13149313))

    def test_sole_exact_midpoint(self):
        keep = [(k,v) for k,vs in suites().items() for v in vs
                if 2*v[0]+3*v[1] == e.K]
        self.assertEqual(keep,[('D',e.A)])
        self.assertEqual(e.code('D',e.A,4,1)[7],94870*60)

    def test_english_precision_is_not_identifying(self):
        def show(m,k):
            pairs = zip(e.weigh(m),[2,1,1])
            return [F(e.quant(x.numerator*f,x.denominator,k),f) for x,f in pairs]
        shown = [F(47435,2),47435,71152]
        self.assertEqual(show(F(47435),'D'),shown)
        self.assertEqual(show(e.real_mean(e.sources()),'N'),shown)
        self.assertNotEqual(show(F(47435),'N'),shown)

    def test_45_distinctions(self):
        a,b = [e.interior(e.forward(t),4) for t in (e.A,e.B)]
        self.assertEqual(sum(x!=y for x,y in zip(a,b)),54)
        self.assertEqual(sum(x//240!=y//240 for x,y in zip(a,b)),18)
        self.assertEqual([F(a[5],240),F(b[5],240)],[F(521785,8),F(260891,4)])

    def test_alias_intervals(self):
        self.assertEqual(e.breaks(4,60),[0,F(1,4),F(1,3),F(1,2),F(3,4),1])
        for g in (60,30):
            self.assertEqual(e.locate(e.breaks(4,g),F(1,2)),(F(1,2),F(3,4)))
            self.assertEqual([t[0] for t in suites()['D'] if
                e.code('D',t,4,g)==e.code('D',e.A,4,g)],list(range(30,45)))

    def test_frozen_union(self):
        for g in (60,30):
            cuts = sorted(set().union(*(e.breaks(n,g) for n in e.C['interior_parts'])))
            self.assertEqual(e.locate(cuts,F(1,2)),(F(1,2),F(14,27)))
            for n in e.C['interior_parts']:
                self.assertEqual(e.code('D',e.A,n,g),e.code('D',(31,0,-31),n,g))

    def test_posthoc_separator(self):
        got = e.design()
        self.assertEqual(got['first_split_30_31'],31)
        self.assertEqual(got['locations'][0],['3',3,75742,75743])

    def test_native_half_labels(self):
        spans = [(0,4)]*27
        a = e.half_arcs(spans)
        self.assertEqual([a.count((u,u+2)) for u in range(3)],[6,12,9])
        self.assertEqual([a[j-1] for j in [27,5,6,17,18,26]],
                         [(0,2),(0,2),(1,3),(1,3),(2,4),(2,4)])

    def test_circular_sweep(self):
        rng=Random(246)
        for _ in range(100):
            a=[(u,u+rng.randrange(1,14)) for u in range(8)]
            b=[rng.randrange(-50,51) for _ in a]
            by_step=[sum((v+d-l)%17 < r-l for (l,r),v in zip(a,b)) for d in range(17)]
            self.assertEqual(e.phase_score(a,b,17),
                             (by_step[0],max(by_step),by_step.index(max(by_step))))

    def test_metrics_and_fingerprints(self):
        r=json.loads((e.HERE/'metrics.json').read_text(encoding='utf-8'))
        for key,h in r['input_sha256_lf'].items():
            self.assertEqual(e.digest(e.ROOT/key),h)
        self.assertEqual(r['shortest_full_D_A_quarter_subset'],
                         {'count':258,'size':3,'first':[1,10,11],'remaining':15})
        self.assertEqual(r['rows']['4/60'][:3],[4129,15,15])
        self.assertEqual(r['joint']['1']['same_A'],[['D',[30,0,-30]]])
        self.assertEqual(max(v['all_affine_best'] for v in r['polar'].values()),18)
        self.assertEqual(r['controls']['endpoint_first_quarters_unique'],1)


if __name__ == '__main__':
    unittest.main()
