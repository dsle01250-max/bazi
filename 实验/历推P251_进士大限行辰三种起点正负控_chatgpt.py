#!/usr/bin/env python3
"""P251: internal decade-limit identifiability; evidence E1 conditional only.
No fetched sources, and no original source manuscript witness S1.
"""
import hashlib
BR='子丑寅卯辰巳午未申酉戌亥'
AGE, JUSU = 29,3
# Wood-3, at ages 29-30: 3rd ten-year sector if first spans 3-12.
offset=(AGE-JUSU)//10
assert offset==2 and (30-JUSU)//10==2
cases={'A':('寅','子','丙申','m12'), 'B':('卯','丑','丙申','m1')}
print('P251 YANG MALE / WOOD-3 internal-decade discriminant')
print('Source E2: 進士之命 chapter 1jvzop8fuom4p: 陽男木三局; 29-30 歲 大限行辰')
print('OTHER SAME-TITLE E2: chapter 1jvzop8funwuh: 陰男金四局, 54後方利達')
print('age29 and age30 decade index [3..12=0,13..22=1,23..32=2]:',offset)
for rule,start_shift in [('R0_first_at_ming',0),('Rplus_first_at_ming_plus_1',1),('Rminus_first_at_ming_minus_1',-1)]:
    for id,(m,b,y,operational) in cases.items():
        result=BR[(BR.index(m)+start_shift+offset)%12]
        print(rule,id,y,operational,'M='+m,'B='+b,'age29-30='+result,'E2_CLAIM_辰='+str(result=='辰'))
# Under conventional first-in-M model, A is compatible and B is not.
assert BR[(BR.index('寅')+2)%12]=='辰'
assert BR[(BR.index('卯')+2)%12]=='巳'
# But if placement of FIRST decade is allowed to vary, B matches with -1 shift.
assert BR[(BR.index('卯')-1+2)%12]=='辰'
print('E1 PASS: conventional R0 favors A, BUT an alternate first-sector phase makes B match.')
print('E2 identity NOT_ESTABLISHED; S1 Ming chart=0; E3 birth=0; E4 historic complete chart=0')
