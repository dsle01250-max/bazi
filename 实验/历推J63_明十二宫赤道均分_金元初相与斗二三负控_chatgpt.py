#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J63: literal late-Ming equal-equator twelve-house algorithm vs two Jin/Yuan conditional phases.
Sources: Xing Yunlu Gujin Lvli Kao vol 43; Jin shi vol21; Yuan shi vol54.
NO direct Song or Jin primary authorship from a Ming manual; no historical paper autopsy.
Requires Python 3 stdlib. Run: python3 实验/历推J63_明十二宫赤道均分_金元初相与斗二三负控_chatgpt.py
"""
import json
from fractions import Fraction as Q
from math import sin, cos, atan2, radians, degrees, sqrt
W_MING=Q(3652578,10000)
EQUATOR_HOUSE=W_MING/12
HALF=EQUATOR_HOUSE/2
MING_ZI_RED_HOST=Q(1135,100)+6-HALF
MING_SOLSTICE_AFTER_RED=Q(39891725,1000000)
eps=23.5
NAMES="角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split()
HOST="危 奎 胃 毕 井 柳 张 轸 氐 尾 斗 女".split()
JIN=[12.75,9.75,16.25,5.75,6,18.25,9.5,23,7,11,9.2568,16,18.25,9.5,17.75,12.75,15.5,11,16.5,.5,9.75,30.5,2.5,13.25,6.75,17.75,20,18.5]
YUAN=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.9,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.5,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75]
J_CUSP=[13.3959,2.3585,4.2433,7.9606,9.4710,4.9526,15.5635,10.4405,1.7777,3.9792,4.3662,2.9191]
Y_CUSP2=[12.6491,1.7363,3.7456,6.8805,8.3494,3.8680,15.2606,10.0797,1.1452,3.0115,2.7685,2.0638]
MING_ECLIPTIC_THREE={"女":2.0891,"危":12.8010,"奎":1.7731}
YUAN_ECLIPTIC_THREE={"女":2.0638,"危":12.6491,"奎":1.7363}
JIN_ECLIPTIC_THREE={"女":2.9191,"危":13.3959,"奎":2.3585}

def historic_widths(mansion_lengths,cusps):
    pos={};total=0
    for host,ln in zip(NAMES,mansion_lengths):
        pos[host]=total;total+=ln
    bounds=[pos[h]+c for h,c in zip(HOST,cusps)]
    return [(bounds[(i+1)%12]-bounds[i])%total for i in range(12)],total

def projection_lengths(phase,total,obliq=eps):
    def ecliptic(ra_deg):
        a=radians(ra_deg)
        return degrees(atan2(sin(a)/cos(radians(obliq)),cos(a)))%360
    edges=[ecliptic(phase+30*i) for i in range(13)]
    return [((edges[i+1]-edges[i])%360)*total/360 for i in range(12)]

def rmse(a,b):
    return sqrt(sum((x-y)**2 for x,y in zip(a,b))/len(a))

def main():
    assert EQUATOR_HOUSE==Q(608763,20000)
    assert HALF==Q(608763,40000)
    assert MING_ZI_RED_HOST==Q(85237,40000)
    assert Q(53608,10000)+Q(2520,100)+Q(720,100)+MING_ZI_RED_HOST==MING_SOLSTICE_AFTER_RED
    # From exact Ming *calendar* RA of 亥 (next after 子), rather than J62 arbitrary 330°.
    ming_ra_ha=(270+float(MING_SOLSTICE_AFTER_RED+EQUATOR_HOUSE)*360/float(W_MING))%360
    assert abs(ming_ra_ha-339.3174930145229)<1e-8
    j,jt=historic_widths(JIN,J_CUSP)
    y2,yt=historic_widths(YUAN,Y_CUSP2)
    yy3=Y_CUSP2.copy();yy3[10]+=1
    y3,_=historic_widths(YUAN,yy3)
    assert abs(jt-365.2568)<1e-8 and abs(yt-365.2575)<1e-8
    result={}
    for name,w,total in [("Jin",j,jt),("Yuan_dou2",y2,yt),("Yuan_dou3",y3,yt)]:
        result[name]={
           "equal_ecliptic":rmse(w,[total/12]*12),
           "J62_RA330_unanchored":rmse(w,projection_lengths(330,total)),
           "late_Ming_RA339_text_anchored":rmse(w,projection_lengths(ming_ra_ha,total))
        }
    expected={"Jin":(1.7078758060493977,0.2177579164919511,0.39481031574883696),
              "Yuan_dou2":(1.7182177239439067,0.5641520576052309,0.4579009634790769),
              "Yuan_dou3":(1.650521780188005,0.300362354665506,0.31612430958384435)}
    for name,targets in expected.items():
        assert all(abs(a-b)<1e-8 for a,b in zip(result[name].values(),targets)),name
    src_ming_yuan=rmse(list(MING_ECLIPTIC_THREE.values()),list(YUAN_ECLIPTIC_THREE.values()))
    src_ming_jin=rmse(list(MING_ECLIPTIC_THREE.values()),list(JIN_ECLIPTIC_THREE.values()))
    assert abs(src_ming_yuan-0.09141104966031158)<1e-10
    assert abs(src_ming_jin-0.6795830020436548)<1e-10
    print(json.dumps({
       "evidence":"E1_RECOMPUTABLE_FROM_LATE_MING_E2_TEXT_NOT_A_SONG_JIN_AUTHORSHIP_CLAIM",
       "ming_equatorial_full_circle_old_deg":str(W_MING),
       "ming_equatorial_one_of_12_old_deg":str(EQUATOR_HOUSE),
       "ming_half_house_old_deg":str(HALF),
       "ming_zi_house_start_in_nu_mansion_red_old_deg":str(MING_ZI_RED_HOST),
       "ming_solstice_to_zi_equatorial_offset_old_deg":str(MING_SOLSTICE_AFTER_RED),
       "ming_ha_house_start_model_RA_deg":round(ming_ra_ha,9),
       "RMSE_per_12_widths_old_deg":{n:{k:round(v,6) for k,v in data.items()} for n,data in result.items()},
       "ming_three_ecliptic_mansion_cusps":MING_ECLIPTIC_THREE,
       "yuan_three_ecliptic_mansion_cusps":YUAN_ECLIPTIC_THREE,
       "jin_three_ecliptic_mansion_cusps":JIN_ECLIPTIC_THREE,
       "three_cusp_RMSE_Ming_Yuan":round(src_ming_yuan,6),
       "three_cusp_RMSE_Ming_Jin":round(src_ming_jin,6),
       "yuan_star_ji_斗_variants":"2.7685 vs 3.7685 BOTH_RETAINED_EARLY_IMPRINT_UNREAD",
       "critical_limits":["Ming direct 12-fold RA algorithm documented ca. 1608 edition, not in Song 1044 ancient hand.",
          "Ming RA phase in 1599/1608 is not Jin's or Yuan's original historical epoch phase.",
          "J62 RA330 was selected without a primary Jin textual epoch anchor.",
          "A fit to 12 segments is not proof of historical transmission or year 657/660.",
          "No early Yuan original character image was read; Qing witnesses of Dou2 are not independent origins.",
          "Original 1608 copy identified by National Central Library catalog, folio not directly inspected."]
    },ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
