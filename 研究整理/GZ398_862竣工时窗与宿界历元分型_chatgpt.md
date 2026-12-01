# GZ398 862竣工时窗与宿界历元分型
前驱 9a9c85586f46c3588c954e0983eb4cd7499013ba。冻结GZ397角度规则，娄0，B长毕井翼氐斗壁短胃参柳亢心危，C同权重基准47435″、牛补余，A等27。
实际Swiss2.10.03 Moshier，JDN2036156 J%7=3(木曜周四)，Lahiri地心，地方平太阳时78.24E、24.53N代理，日出5.74853160046h、日落18.0789864901h。tithi14离角156..168°，进入5.6590577513h、终29.0981634725h（次日），日出距起仅5.36843095min，日出离角156.046219846°、月经319.053659360°。0/6/12/18/24/30h月经315.842143901/319.193857997/322.531711062/325.855440962/329.164808479/332.459599796，A/B/C宿危室室/危室室/室室室/室室室/室壁壁/室壁壁，tithi13/14/14/14/14/15。
室界A320..333.333333333，B313.333333333..326.666666667，C313.882638889..327.059027778。进入/退出地方时A7.446792606/31.595630302，B−4.475238651/19.468358623，C−3.496522682/20.179112697h。日出取宿A危B/C室，条件支持不等宿；实际碑明言柱完成，不记日出。民日0..24同时tithi14+室的时长A16.553207394 B13.809300872 C14.520054946h；白昼日出日落交集A10.632193884 B/C12.330454890h，三套均可能，不排等分。等分在日出后1.698261006h进入；若固定现代Raman岁差模式，日出月经320.499965992°，A/B/C皆室；Lahiri319.053659360，Fagan-Bradley318.170452318，KP319.150516992，后三为危室室。不同现代历元预设敏感性而非历史历元锁定。tithi日出仅5min余量，不以精确现代数字冒古代可观测精度。
旧1888计算日出后等分21h24m24s、不等9h28m，tithi14终22h34m36s，等分仍有1h10m12s重叠。1890平日出后三模型21h01/9h12/9h51、tithi14终22h47，等分重叠1h46。旧算法以柱竣工应在白昼作为推理，现代模型三套均有白昼交集，不能独立确证具体历史坐标。旧平日出/地点及古星历未重建，不直接认定古计算错误，亦不调现代相位。1888/1890非独立碑，来源共享。无木星年名；Āśvayuja为月，Vṛhaspati星期。月名未独立从朔月重建。
实际Python分块：
```python
import swisseph as swe,numpy as np
from scipy.optimize import brentq
swe.set_sid_mode(swe.SIDM_LAHIRI)
j=swe.julday(862,9,10,12,swe.JUL_CAL)
lon,lat=78.24,24.53;t0=j-.5-lon/360
names="娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危室壁奎"
g=np.array([1.5 if h in "毕井翼氐斗壁" else .5 if h in "胃参柳亢心危" else 0 if h=="牛" else 1 for h in names]);models={}
for k,b in [('A',360/27),('B',360/27),('C',47435/3600)]:
 v=g.copy()
 if k=='A':v=(v>0).astype(float)
 v*=b
 if k=='C':v[names.index('牛')]=360-v.sum()
 models[k]=(np.r_[0,np.cumsum(v)],names)
def L(t,p=swe.MOON):return swe.calc_ut(t,p,swe.FLG_MOSEPH|swe.FLG_SIDEREAL)[0][0]
def labels(x):return ''.join(n[np.searchsorted(e,x,side='right')-1] for e,n in models.values())
def elong(t):return (L(t)-L(t,swe.SUN))%360
def hr(t):return (t-t0)*24
def rootang(v):return brentq(lambda t:L(t)-v,t0-1,t0+2)
print(swe.version,j,int(j)%7)
for h in [0,6,12,18,24,30]:
 t=t0+h/24;print(h,L(t),elong(t),int(elong(t)//12)+1,labels(L(t)))
ret,rr=swe.rise_trans(t0,swe.SUN,swe.CALC_RISE,(lon,lat,0),0,15,swe.FLG_MOSEPH);sunrise=rr[0]
ret,rr=swe.rise_trans(sunrise,swe.SUN,swe.CALC_SET,(lon,lat,0),0,15,swe.FLG_MOSEPH);sunset=rr[0]
t14=brentq(lambda t:elong(t)-156,t0,t0+1);t15=brentq(lambda t:elong(t)-168,t0,t0+2)
print(hr(sunrise),hr(sunset),hr(t14),hr(t15),L(sunrise),elong(sunrise),labels(L(sunrise)))
for k,(e,n) in models.items():
 i=n.index("室");a,b=[hr(rootang(v)) for v in e[i:i+2]]
 print(k,e[i:i+2],a,b,max(0,min(b,hr(t15),24)-max(a,hr(t14),0)),max(0,min(b,hr(sunset),hr(t15))-max(a,hr(sunrise),hr(t14))))
for sid in [swe.SIDM_LAHIRI,swe.SIDM_FAGAN_BRADLEY,swe.SIDM_RAMAN,swe.SIDM_KRISHNAMURTI]:
 swe.set_sid_mode(sid);x=L(sunrise);print(sid,x,labels(x))
swe.set_sid_mode(swe.SIDM_LAHIRI)
```
保存等价整合未另CLI/CI。下一GZ399优先Fleet/Dikshit XVII p1–6/331–338的木星十二年偕日升宿分组与早期Gupta Maha-Magha等独立铭文（先审旧AGENTS），分开实际见、角距代理、平宫周期和60年名，关注三宿模型辨识力。并留Kielhorn XIX #31/#28及南印度历史日期，寻找明定日出/时刻的证据；不以现代选相位消反例。E4无新增/E5 OPEN。