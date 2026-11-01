#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""唐新测东七宿：已固定7个候选距星，检验两星共同零点猜想。
Run: python 实验/唐新测东七宿_去极七维_共偏移与极点漂移_20261101_chatgpt.py
Requirements: Python3, pyswisseph 2.10.x, numpy. No network.
Historical text: 新唐书 历志 旧经/今测; 7 ICRS rows read from existing repository JSON.
The pole-shift fit is explicitly post hoc exploratory; not a historical instrument reconstruction.
"""
from pathlib import Path
import json
import tempfile
import numpy as np
import swisseph as swe

ROOT=Path(__file__).resolve().parents[1]
CAT=ROOT/'数据'/'东七宿_唐宋距星身份_现代恒星候选与原文出处_20261101_chatgpt.json'
LABELS=list('角亢氐房心尾箕')
TANG_NEW=np.array([93.5,91.5,98,110.5,110,124,120],dtype=float)
TANG_OLD=np.array([91,89,94,108,108,120,118],dtype=float)
UNIT=360/365.25
YEARS=[650,700,724,765,800,900,1050,1106]


def at_year(y,names):
    jd=swe.julday(y,7,1,0,swe.JUL_CAL)
    data=[]
    for name in names:
        vals,_,flags=swe.fixstar_ut(name,jd,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)
        assert flags&swe.FLG_EQUATORIAL
        data.append((vals[0],vals[1]))
    return np.array(data)


def fit_loo(x,y):
    beta=np.linalg.lstsq(x,y,rcond=None)[0]
    left=[]
    for i in range(len(y)):
        other=np.arange(len(y))!=i
        b=np.linalg.lstsq(x[other],y[other],rcond=None)[0]
        left.append(y[i]-x[i]@b)
    return float(np.mean(abs(y-x@beta))),float(np.mean(np.abs(left))),float(np.max(np.abs(left))),beta


def main():
    star=json.loads(CAT.read_text(encoding='utf-8'))['star_candidates'][:7]
    assert [s['mansion'] for s in star]==LABELS
    with tempfile.TemporaryDirectory(prefix='east7_tang_') as temp:
        Path(temp,'sefstars.txt').write_text('\n'.join(s['icrs'] for s in star)+'\n',encoding='ascii')
        swe.set_ephe_path(temp)
        for year in YEARS:
            pos=at_year(year,[s['common'] for s in star])
            polar=90-pos[:,1]
            err=polar-TANG_NEW*UNIT
            print('Year',year,'residual',[round(float(x),3) for x in err],
                  'mean',round(float(np.mean(err)),3),
                  'range',round(float(np.ptp(err)),3))
            if year!=724:
                continue
            print('Tang 724 new errors by mansion:',dict(zip(LABELS,[round(float(x),3) for x in err])))
            print('Tang 724 old MAE',round(float(np.mean(abs(polar-TANG_OLD*UNIT))),3))
            print('new uncorrected MAE',round(float(np.mean(abs(err))),3))
            ra=np.deg2rad(pos[:,0])
            models={
                'constant':np.ones((7,1)),
                'pole_2parameter':np.column_stack((np.cos(ra),np.sin(ra))),
                'pole_plus_intercept_3parameter':np.column_stack((np.ones(7),np.cos(ra),np.sin(ra)))
            }
            for title,x in models.items():
                ins,loo,worst,coeff=fit_loo(x,err)
                print(title,'inMAE',round(ins,3),'LOO_MAE',round(loo,3),
                      'LOO_max',round(worst,3),'coeff',np.round(coeff,3))
            assert np.ptp(err)>2.5
            assert abs(err[1]-err[2])<0.2
            assert fit_loo(models['constant'],err)[1]>.7
            assert fit_loo(models['pole_2parameter'],err)[1]>.7
    print('PASS: two-star match fails seven-star fixed-offset control.')


if __name__=='__main__':
    main()
