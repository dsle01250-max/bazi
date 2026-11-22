#!/usr/bin/env python3
"""P245: typed interpretation, NOT an ancient complete natal chart verification.
Two book witnesses E2:
  星命溯源卷4: 辛卯十月十五戌時 畢十三度坐命 土月同躔在卯
               26中進士 46二三品 盡是水日在卯 夜生人用身度昴日為主
  星學大成 (四庫本) 宮宿歌: 胃昴畢酉趙金牛
No physical ink S1, no independent historical birth E3, no verified natal B E4.
"""
from itertools import product

MANSIONS=('角','亢','氐','房','心','尾','箕','斗','牛','女','虛','危','室','壁',
          '奎','婁','胃','昴','畢','觜','參','井','鬼','柳','星','張','翼','軫')
RULERS=('木','金','土','日','月','火','水')
BRANCH='子丑寅卯辰巳午未申酉戌亥'
GROUPS={
 '辰':'角亢', '卯':'氐房心','寅':'尾箕','丑':'斗牛','子':'女虛危',
 '亥':'室壁','戌':'奎婁','酉':'胃昴畢','申':'觜參','未':'井鬼',
 '午':'柳星張','巳':'翼軫'}
assert len(MANSIONS)==28 and len(set(MANSIONS))==28
assert set(''.join(GROUPS.values()))==set(MANSIONS)
assert sum(len(v) for v in GROUPS.values())==28

def ruler(mansion): return RULERS[MANSIONS.index(mansion)%7]
def palace(mansion): return next(k for k,v in GROUPS.items() if mansion in v)

def main():
 print('P245 TYPE TEST: all source data conditional E2; NO original ink S1 nor independently dated birth E3/E4/E5')
 for mansion in MANSIONS: assert ruler(mansion) in RULERS
 assert ruler('昴')=='日' and ruler('畢')=='月'
 assert MANSIONS.index('畢')-MANSIONS.index('昴')==1
 print('28_MANSION_RULER PASS 昴=日 畢=月; here 日/月 are RULER_NAMES, not solar/lunar longitudes')
 assert palace('昴')==palace('畢')=='酉'
 m=BRANCH.index(palace('畢'))
 b=BRANCH.index(palace('昴'))
 opposite=(m+6)%12
 assert b==m and b!=opposite
 print('E2_CONDITIONAL natal 命度畢13 → M=酉, 身度昴 → B=酉; opposed_M=卯; NONOPPOSITE')
 # If the E2 paragraph is naively made into one natal five-field sky chart,
 # body-role predictions based on P238 are inconsistent with the reported 身度.
 # This intentionally demonstrates that role coercion is unsafe, NOT that the
 # four historically proposed functions are refuted.
 L=BRANCH.index('卯'); H=BRANCH.index('戌')
 pred={'D':L,'LF':(L+9-H)%12,'LR':(L+H-9)%12,'A':opposite}
 for name,index in pred.items():
  print('HYPOTHETICAL_NATAL',name,'body',BRANCH[index], 'matches_reported_身度宫',index==b)
 assert all(index!=b for index in pred.values())
 print('COERCION_NEGATIVE_CONTROL PASS naive all-four mismatch; INVALID to use as E4 falsification without time & role proof')
 # The phrase about ages 26 and 46 allows a distinct TIME_LAYER for 水日在卯:
 # record 2x2 possibilities; a physical co-natal Sun/Moon contradiction occurs
 # only when BOTH the moon and sun clauses refer to natal locations in the
 # SAME coordinate system, not merely because the paragraph is contiguous.
 for moon_natal, sun_natal in product((False,True),repeat=2):
  contradiction=(moon_natal and sun_natal)
  print('TIME_LAYER', 'moon_is_natal',moon_natal,'sun_is_natal',sun_natal,
        'conditional_same_sign_fullmoon_problem',contradiction)
 assert sum(a and b for a,b in product((False,True),repeat=2))==1
 print('TIME_LAYER PASS 1/4 co-natal hypotheses triggers the conditional full-moon contradiction; must read original context')
 # Semantic difference: 28-mansion RULER=日 need not equal true Sun 黄经;
 # 28-mansion DOMICILE=酉 need not equal body palace for a different algorithm.
 print('STOP_RULE: 1620 modern facsimile needs copy/version verification, 2013 publisher description is S0/E2 not original chart')
 print('STATUS E1_PASS E2_CONDITIONAL S1_BLOCKED E3_BLOCKED E4_BLOCKED E5_OPEN')

if __name__=='__main__':main()
