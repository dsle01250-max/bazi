#!/usr/bin/env python3
"""P252 E1 joint identifiability: sex/yin-yang, wood-3, age29-30 = Chen.
Historical source identity NOT established. No ephemerides or historical bytes.
"""
STEMS='甲乙丙丁戊己庚辛壬癸'
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
# 30 consecutive two-jiazi nanyin elements (classical sexagenary order).
PAIRS=list('金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水')
assert len(PAIRS)==30
JIAZI=[STEMS[i%10]+BRANCHES[i%12] for i in range(60)]
NAYIN={JIAZI[i]:PAIRS[i//2] for i in range(60)}
TIGER={'甲':'丙','己':'丙','乙':'戊','庚':'戊','丙':'庚','辛':'庚','丁':'壬','壬':'壬','戊':'甲','癸':'甲'}

def ming_branch(month,hour='亥'):
    return BRANCHES[(2+month-1-BRANCHES.index(hour))%12]

def palace_pillar(year_stem,branch):
    # CRITICAL: walk FORWARD from Yin through a full 12-branch ring; Chou is +11 not -1.
    # A naive signed branch subtraction changes the stem by two and gives a false result.
    return STEMS[(STEMS.index(TIGER[year_stem])+(BRANCHES.index(branch)-2)%12)%10]+branch

AGE=29; START_AGE=3; STEP=(AGE-START_AGE)//10
assert STEP==2 and (30-START_AGE)//10==2
print('P252 joint inversion | E1 conditional; ancient Jinshi-chart identity S1=0')
print('ITEM-A E2: 陽男木三局; 29-30歲大限行辰')
print('WOOD first decade assumed ages 3..12, decade index 29/30=2; +branch direction for yang-male')
for scheme,first_shift in [('R0-first-at-M',0),('R1-first-at-parent',1),('NEG-first-at-brother',-1)]:
    req=BRANCHES[(BRANCHES.index('辰')-STEP-first_shift)%12]
    candidates=[]
    for y in '甲丙戊庚壬':
        pillar=palace_pillar(y,req)
        if NAYIN[pillar]=='木':
            candidates.append((y,pillar))
    print(scheme,'required_M='+req,'yang-year+wood3='+str(candidates))
    if scheme=='R0-first-at-M': assert candidates==[('丙','庚寅')]
    if scheme=='R1-first-at-parent': assert candidates==[('壬','癸丑')]
    if scheme=='NEG-first-at-brother': assert candidates==[('丙','辛卯')]
# If the Scholar's 1536 Bing-Shen birth is indeed *this* ITEM-A (still unknown):
for month in [11,12,1]:
    m=ming_branch(month)
    pillar=palace_pillar('丙',m)
    print('BING birth | operational-month='+str(month),'ming='+m,'pillar='+pillar,'nayin='+NAYIN[pillar],
          'limitR0='+BRANCHES[(BRANCHES.index(m)+STEP)%12],
          'limitR1='+BRANCHES[(BRANCHES.index(m)+STEP+1)%12])
assert (ming_branch(12),NAYIN[palace_pillar('丙',ming_branch(12))])==('寅','木')
assert (ming_branch(1),NAYIN[palace_pillar('丙',ming_branch(1))])==('卯','木')
assert (ming_branch(11),NAYIN[palace_pillar('丙',ming_branch(11))])==('丑','土')
assert NAYIN['癸丑']=='木'
# Frozen forward-index controls: 丙寅起庚，丙年十二月辛丑壁上土；壬寅起壬，壬年十二月癸丑桑柘木.
assert palace_pillar('丙','丑')=='辛丑' and NAYIN['辛丑']=='土'
assert palace_pillar('壬','丑')=='癸丑' and NAYIN['癸丑']=='木'
print('ASSERTIONS PASS: R0->(丙,庚寅); R1->(壬,癸丑); no Bing-year candidate under R1 for Item-A.')
print('CAVEAT: identity of the scholarly birth with ITEM-A unverified; original plate S1=0; birth E3=0, full E4=0.')
