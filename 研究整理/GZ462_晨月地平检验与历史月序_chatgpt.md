# GZ462 晨月地平检验与历史月序
前驱 cba0468b3c8ae20e56c7aaa6dc506b03b5743aa6。2026-12-02。实际查《宋史》82 https://zh.wikisource.org/wiki/宋史/卷082 L155–158，1186八月廿九晨月仅拟验，1188十月晦尤袤实际奏东方晨月；孝宗解释翌十一月合朔申时。另1188十一月下弦廿四/廿三争议。查 https://www.chengxua.com/lishi/LiaoJinYuan_calendars_simp.html L3986–3999、4019–4031，现代历史朔闰表儒略历1186闰七月8/17、八月9/15、九月10/14；1188十月10/22、十一月11/20，无闰。GZ461候选与两年各12个当年列出朔地址（1186含闰7、未计跨年十二月）24/24吻合；未验历表编算来源独立性，非颁历原件。史月序得到二手表支持。
## 实际运行 Python（Swiss Ephemeris 2.10.03 Moshier, scipy brentq）
```python
import swisseph as s
from scipy.optimize import brentq
F=s.FLG_MOSEPH
def lon(j,p): return s.calc_ut(j,p,F)[0][0]
def signed(j): return (lon(j,s.MOON)-lon(j,s.SUN)+180)%360-180
def coords(j,p,site):
    s.set_topo(*site)
    eq=s.calc_ut(j,p,F|s.FLG_EQUATORIAL|s.FLG_TOPOCTR)[0]
    return s.azalt(j,s.EQU2HOR,site,0,10,eq[:3])
sites={'临安':(120.17,30.25,0),'岳台代理':(114.3,34.8,0)}
for y,m,d in [(1186,10,13),(1186,10,14),(1188,11,19),(1188,11,20)]:
    j=s.julday(y,m,d,0,s.JUL_CAL)
    for name,site in sites.items():
        midnight=j-site[0]/360
        conj=brentq(signed,j-1,j+2.5,xtol=1e-9)
        for h in [-12,-6,0]:
            t=brentq(lambda a:coords(a,s.SUN,site)[1]-h,midnight+.12,midnight+.4,xtol=1e-9)
            mo=coords(t,s.MOON,site)
            ph=s.pheno_ut(t,s.MOON,F)
            print(y,m,d,name,h,(t-midnight)*24,mo[1],(mo[0]+180)%360,ph[2],ph[1],(conj-t)*24,(conj-midnight)*24)
j=s.julday(1186,10,30,0,s.JUL_CAL)
full=brentq(lambda t:(lon(t,s.MOON)-lon(t,s.SUN))%360-180,j-1,j+1)
print(s.revjul(full,s.JUL_CAL))
for name,site in sites.items():
    mid=j-site[0]/360
    rise=brentq(lambda a:coords(a,s.SUN,site)[1],mid+.2,mid+.4)
    print(name,(full-mid)*24,(rise-mid)*24,(full-rise)*1440)
```
## 实际结果
临安/岳台代理各按太阳中心高度−12/−6/0°，以下数组为月球中心几何高度（度）：
1186-10-13 临安[5.620723,11.361206,17.089337] 岳台[5.192893,10.899496,16.578833]；
1186-10-14 临安[-6.970635,-1.240844,4.485180] 岳台[-7.323661,-1.610843,4.093265]；
1188-11-19 临安[5.308047,10.542144,15.648489] 岳台[4.093481,9.235362,14.220930]；
1188-11-20 临安[-8.082977,-2.656238,2.723938] 岳台[-8.937518,-3.534790,1.81199998]。
−6°临安四日地心距角[18.425541,5.913257,20.843982,8.104078]°，照明比例[.0257604,.00267434,.03288008,.00501795]，距合朔小时[35.428084,11.416445,35.117504,11.103948]。月面照明不是古史的“月体一分”同量。合朔临安当地平太阳时1186-10-14 17.114068h、1188-11-20 17.291988h；岳台代理16.722734/16.900655h。史称申时为历算，现代临安均略过17时，不宣称精确吻合。晨月与小尽相容，翌日低几何高度与距角不证一定不可见。无折射/地形遮挡/消光/云层或Yallop/Odeh模型；几何高度不等肉眼可见。经纬为现代地点代理、UT和delta-T为星历模型，非古观测钟。GZ461古晷漏9月定望差1.072min，现代真实满月为1186-10-29 23.087002 UT，临安地方平太阳时10/30 7.098336h、太阳中心0° 6.379888h、差43.106856min；岳台6.707002/6.503906h、差12.185811min。古候选与现代两址均望在日出之后，但差量不同，不认古日出误差或太史退日原因。古定望并非食甚，1186这次非9/30月食事件。未改古参数。
状态增量：已实跑24观测点、独立满月根和2址日出、两年24朔地址比较。未加完整交食门控、大小月整形、独立CLI/CI/P1–P8 NOT_RUN；根状态/日志此前读空未覆盖；E4不升格/E5 OPEN，原影及1059 D→H/GZ208–230旧缺口保留。