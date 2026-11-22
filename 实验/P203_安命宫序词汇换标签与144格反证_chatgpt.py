#!/usr/bin/env python3
"""P203: E1 conditional formula tests only; NOT a Korean manuscript transcription validator."""
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
KR_LABELS = ('命', '兄弟', '妻', '子息', '财帛', '疾厄', '迁移', '奴仆', '官禄', '田宅', '福德', '相貌')
E2_LABELS = ('命', '兄弟', '妻妾', '子女', '财帛', '疾厄', '迁移', '奴仆', '官禄', '田宅', '福德', '父母')

def palaces(month: int, hour: int):
    if not 1 <= month <= 12 or not 0 <= hour < 12:
        raise ValueError('month/hour out of range')
    ming = (month + 1 - hour) % 12
    shen = (month + 1 + hour) % 12
    return ming, shen, tuple((ming - i) % 12 for i in range(12))

def main():
    assert [i for i,(a,b) in enumerate(zip(KR_LABELS,E2_LABELS)) if a != b] == [2,3,11]
    checks = {'palace_slots': 0, 'six_six_shift': 0, 'reverse_direction_counterexample': 0, 'name_swaps': 0}
    for m in range(1, 13):
        for h in range(12):
            M,S,positions = palaces(m,h)
            assert positions[0] == M and positions[-1] == ((M - 11) % 12)
            assert (M+S-2*(m+1)) % 12 == 0
            assert (S-M-2*h) % 12 == 0
            checks['palace_slots'] += 1
            m2 = ((m+5)%12)+1
            h2 = (h+6)%12
            assert palaces(m2,h2) == (M,S,positions)
            checks['six_six_shift'] += 1
            assert dict(zip(KR_LABELS,positions))['相貌'] == positions[11]
            assert dict(zip(E2_LABELS,positions))['父母'] == positions[11]
            checks['name_swaps'] += 1
    assert palaces(1,0)[:2] == (2,2)
    assert palaces(1,1)[:2] == (1,3)
    assert (3,1) != palaces(1,1)[:2]
    checks['reverse_direction_counterexample'] += 1
    print('P203 E1 conditional tests PASS:', checks)
    print('NOTICE: Korean original text double reading and NaYin table values NOT VERIFIED.')

if __name__ == '__main__':
    main()
