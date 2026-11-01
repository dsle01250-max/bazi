#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""亢、氐两轴负对照：宋不同历元与古度换算是否能共同消除去极残差？
Run: python 实验/亢氐_去极度历元与古度_两轴负控_20261101_chatgpt.py
Dependencies: Python3, pyswisseph 2.10.x. The ICRS catalog subset derives from
数据/东七宿_唐宋距星身份_现代恒星候选与原文出处_20261101_chatgpt.json
Do not assume Wenxian Tongkao polar distances and Chongning RA widths are
simultaneous or uniformly measured. This is a sensitivity test, not a fit.
"""
from pathlib import Path
import tempfile
import swisseph as swe

STARS = [
    'Spica,alVir,ICRS,13,25,11.57937,-11,09,40.7501,-42.35,-30.67,1,13.06,0.97,-10,3672',
    'Kang,kaVir,ICRS,14,12,53.74538,-10,16,25.3340,7.25,139.88,-4.38,12.8,4.21,-09,3878',
    'Zubenelgenubi,al-2Lib,ICRS,14,50,52.71309,-16,02,30.3955,-105.68,-68.4,-10,43.03,2.75,-15,3966',
    'Fang,piSco,ICRS,15,58,51.11324,-26,06,50.7886,-11.42,-26.83,-7.4,5.57,2.91,-25,11228',
]
LABELS = ['Spica', 'Kang', 'Zubenelgenubi', 'Fang']
HIST_POLAR_DU = (96.0, 104.5)
CHONGNING_RA_DU = (9.25, 16.0)
DU_TOTAL = 365.2572


def calc(year):
    jd = swe.julday(year, 7, 1, 0, swe.JUL_CAL)
    positions = []
    for name in LABELS:
        value, _, flags = swe.fixstar_ut(name, jd, swe.FLG_MOSEPH | swe.FLG_EQUATORIAL)
        assert flags & swe.FLG_EQUATORIAL
        positions.append((value[0], value[1]))
    polar = [90 - positions[i][1] for i in (1, 2)]
    ra = [(positions[i+1][0] - positions[i][0]) % 360 for i in (1, 2)]
    factor = 360.0 / DU_TOTAL
    return (polar,
            [polar[i] - HIST_POLAR_DU[i] * factor for i in range(2)],
            [ra[i] - CHONGNING_RA_DU[i] * factor for i in range(2)])


def main():
    with tempfile.TemporaryDirectory(prefix='star_kang_di_') as temp:
        Path(temp, 'sefstars.txt').write_text('\n'.join(STARS) + '\n', encoding='ascii')
        swe.set_ephe_path(temp)
        print('Swiss Ephemeris', swe.version, 'MOSEPH; Julian July 1; equatorial of date')
        for y in (724, 900, 960, 1006, 1011, 1050, 1106, 1150, 1206, 1280):
            polar, err, raerr = calc(y)
            print(f'{y}: polar K/D={polar[0]:.3f}/{polar[1]:.3f}; '
                  f'polar residual={err[0]:+.3f}/{err[1]:+.3f}; '
                  f'Chongning RA residual={raerr[0]:+.3f}/{raerr[1]:+.3f}')
        best = min((max(abs(e) for e in calc(y)[1]), y) for y in range(1006, 1207))
        print('Minimax 1006..1206:', best)
        assert best[0] > 1.0
        p1106 = calc(1106)[0]
        print('360 as historical unit (NEGATIVE CONTROL):',
              [round(p1106[i] - HIST_POLAR_DU[i], 3) for i in range(2)])
        p724 = calc(724)[0]
        for label, idx, old in [
            ('Tang Kang old89', 0, 89), ('Tang Kang new91.5', 0, 91.5),
            ('prior Kaiyuan Kang80', 0, 80), ('Tang Di old94', 1, 94),
            ('Tang Di new98', 1, 98)
        ]:
            print(label, round(p724[idx] - old * 360/365.25, 3))
        assert abs((p724[0]-91.5*360/365.25) -
                   (p724[1]-98*360/365.25)) < 0.3
    print('PASS: Song common epoch cannot bring both absolute polar residuals under 1 degree.')


if __name__ == '__main__':
    main()
