#!/usr/bin/env python3
"""P204 conditional discriminators. Candidate readings MUST NOT be promoted to S1.

Compare three TEXTUAL candidates KR manuscript vs seven-volume electronic text.
This checker does not authenticate Korean handwriting or prove a lineage.
"""
from collections import Counter

STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'

def age_model(year_index, hour_index):
    if not (0 <= year_index < 60 and 0 <= hour_index < 12):
        raise ValueError('Year cycle 0..59 and hour 0..11 only')
    g = STEMS[year_index % 10]
    z = BRANCHES[year_index % 12]
    qy = (('亥', '酉') if g in '丙丁' else None, ('亥', '戌') if g in '丙丁' else None)
    # Traditional E2: 巳酉丑 火卯 铃戌. Candidate Korean text: 火戌 铃卯.
    if z in '巳酉丑':
        e_fire = ((BRANCHES.index('卯') + hour_index) % 12, (BRANCHES.index('戌') + hour_index) % 12)
        k_fire = ((BRANCHES.index('戌') + hour_index) % 12, (BRANCHES.index('卯') + hour_index) % 12)
    else:
        e_fire = k_fire = None  # Other year-branch groups not compared
    sihua = ('左輔', '天府') if g == '壬' else (None, None)
    return {
        'year': g + z, 'hour': BRANCHES[hour_index],
        'quyue_mismatch': (qy[0] != qy[1]) if qy[0] is not None else False,
        'huoling_mismatch': (k_fire != e_fire) if k_fire is not None else False,
        'huake_mismatch': (sihua[0] != sihua[1]) if sihua[0] is not None else False,
    }

def main():
    rows = [age_model(y, h) for y in range(60) for h in range(12)]
    assert len(rows) == 720 and len({x['year'] for x in rows}) == 60
    c = Counter()
    for r in rows:
        n = sum((r['quyue_mismatch'], r['huoling_mismatch'], r['huake_mismatch']))
        c[n] += 1
        for k in ('quyue_mismatch', 'huoling_mismatch', 'huake_mismatch'):
            if r[k]: c[k] += 1
    assert c['quyue_mismatch'] == 144
    assert c['huoling_mismatch'] == 180
    assert c['huake_mismatch'] == 72
    assert c[2] == 36 and c[1] == 324 and c[0] == 360 and c[3] == 0
    assert sum(c[n] for n in range(4)) == 720
    assert age_model(3, 0)['quyue_mismatch']  # 丁卯
    assert age_model(5, 0)['huoling_mismatch']  # 己巳
    assert age_model(8, 0)['huake_mismatch']  # 壬申
    print('P204 CONDITIONAL VARIANT CHECK PASS')
    print('720 sexagenary-year/hour combos; mismatch >=1: 360; exactly 2: 36')
    print('QY:',c['quyue_mismatch'],'FireBell:',c['huoling_mismatch'],'HuaKe:',c['huake_mismatch'])
    print('WARNING: mathematical sensitivity only; not a historical sample or manuscript S1 pass')

if __name__ == '__main__':
    main()
