#!/usr/bin/env python3
# coding: utf-8
"""P164 Taiyi baoliu 'receipt-qi day': index direction/inclusion ambiguity.

E1 finite algebra; E2 text transcriptions; no first-hand original glyph
authentication or historical real-person blind E3.
Sources:
 G: Gujin Tushu Jicheng, art dian 698, v478/39 〈起大限小限式〉.
 T: Taiyi Tongzong Baojian juan 19, 〈明命法行百六之限〉.
Run: python3 实验/历推P164_百六受炁干支方向_两种含首与上刻门禁_chatgpt.py
"""
from itertools import product
import unittest

GAN="甲乙丙丁戊己庚辛壬癸"
ZHI="子丑寅卯辰巳午未申酉戌亥"
CYCLE=tuple(GAN[i%10]+ZHI[i%12] for i in range(60))

def sexagenary_index(gz:str)->int:
    if gz not in CYCLE:raise ValueError("invalid coherent sexagenary day")
    return CYCLE.index(gz)

def move(start:str,n:int,direction:int,include_start:bool)->str:
    """direction +1=positive 甲子序号, -1=negative; include start means count first."""
    if direction not in (-1,+1):raise ValueError("direction +/-1")
    if not isinstance(n,int) or not (1<=n<=60):raise ValueError("1..60")
    delta=n-1 if include_start else n
    return CYCLE[(sexagenary_index(start)+direction*delta)%60]

def all_four(start:str,n:int)->dict[str,str]:
    return {
      "forward_exclusive":move(start,n,+1,False),
      "forward_inclusive":move(start,n,+1,True),
      "reverse_exclusive":move(start,n,-1,False),
      "reverse_inclusive":move(start,n,-1,True),
    }

def traditional_bailiu_sum(day_stem:int,day_branch:int,day_nayin:int,
                           hour_stem:int,hour_branch:int,hour_nayin:int)->int:
    """Supplied five-element generated numbers; validate only the modular operator.
    Mapping each stem/branch/nayin to a generated number requires a named source.
    """
    return (day_stem+day_branch+day_nayin +
            hour_stem+hour_branch+hour_nayin+55)

SOURCE_EXAMPLES=(
 dict(source="G697_698",date="辛未",hour="庚寅",day_numbers=(7,8,15),
      hour_numbers=(8,7,11),total=111,residue=51,attested="壬戌",
      candidate="forward_exclusive"),
 dict(source="T_NGJ19",date="甲子",hour="丙寅",day_numbers=(11,7,13),
      hour_numbers=(9,11,9),total=115,residue=55,attested="庚午",
      candidate="reverse_inclusive"),
)

UPPER_LOWER_DEMONSTRATIONS={
 "celestial_ming": {"base":"午","upper":"辰","lower":"申"},
 "earth_shen_positive": {"base":"寅","upper":"丑","lower":"卯"},
 "earth_shen_negative": {"base":"寅","upper":"卯","lower":"丑"},
}
def unchanged_day_quantities(three_nums:tuple[int,int,int],quarter:str):
    """Text says 三數並無加減 for upper/lower subdivisions of SAME birth day.
    This rule is NOT an astronomical interpolation of every celestial angle.
    """
    if quarter not in ("upper","original","lower"):
        raise ValueError("unknown time subdivision")
    if len(three_nums)!=3:raise ValueError("requires 3 count residues")
    return tuple(three_nums)

class P164Tests(unittest.TestCase):
    def test_six_stem_twelve_branch_generation(self):
        self.assertEqual(len(CYCLE),60)
        self.assertEqual(len(set(CYCLE)),60)
        self.assertEqual((CYCLE[0],CYCLE[7],CYCLE[16],CYCLE[58]),
                         ("甲子","辛未","庚辰","壬戌"))
    def test_G_transcription_example_four_predictions(self):
        ex=SOURCE_EXAMPLES[0]
        n=traditional_bailiu_sum(*ex["day_numbers"],*ex["hour_numbers"])
        self.assertEqual(n,111)
        self.assertEqual(n%60,ex["residue"])
        self.assertEqual(all_four(ex["date"],51),{
          "forward_exclusive":"壬戌","forward_inclusive":"辛酉",
          "reverse_exclusive":"庚辰","reverse_inclusive":"辛巳"})
        self.assertEqual(all_four(ex["date"],51)[ex["candidate"]],
                         ex["attested"])
    def test_T_transcription_example_four_predictions(self):
        ex=SOURCE_EXAMPLES[1]
        n=traditional_bailiu_sum(*ex["day_numbers"],*ex["hour_numbers"])
        self.assertEqual(n,115)
        self.assertEqual(n%60,ex["residue"])
        self.assertEqual(all_four(ex["date"],55),{
          "forward_exclusive":"己未","forward_inclusive":"戊午",
          "reverse_exclusive":"己巳","reverse_inclusive":"庚午"})
        self.assertEqual(all_four(ex["date"],55)[ex["candidate"]],
                         ex["attested"])
    def test_global_irreconcilability_of_two_inferred_conventions(self):
        tested=0
        for start,n in product(CYCLE,range(1,61)):
            self.assertNotEqual(move(start,n,+1,False),
                                move(start,n,-1,True))
            tested+=1
        self.assertEqual(tested,3600)
        # An identity would require 2n-1 ==0 mod60, impossible for odd 2n-1.
    def test_hour_subdivision_does_not_change_counts(self):
        for nums in ((188,44,8),(190,46,10),(1,1,1),(720,72,12)):
            for quarter in ("upper","original","lower"):
                self.assertEqual(unchanged_day_quantities(nums,quarter),nums)
        self.assertEqual(UPPER_LOWER_DEMONSTRATIONS["celestial_ming"],
                         {"base":"午","upper":"辰","lower":"申"})
        self.assertEqual(UPPER_LOWER_DEMONSTRATIONS["earth_shen_positive"],
                         {"base":"寅","upper":"丑","lower":"卯"})
        self.assertEqual(UPPER_LOWER_DEMONSTRATIONS["earth_shen_negative"],
                         {"base":"寅","upper":"卯","lower":"丑"})
    def test_invalid_ganzhi_or_direction_does_not_silent_coerce(self):
        with self.assertRaises(ValueError):sexagenary_index("甲丑")
        with self.assertRaises(ValueError):move("甲子",51,0,False)
        with self.assertRaises(ValueError):move("甲子",0,1,False)
        with self.assertRaises(ValueError):unchanged_day_quantities((1,2,3),"minute")

if __name__=="__main__":
    unittest.main(verbosity=2)
