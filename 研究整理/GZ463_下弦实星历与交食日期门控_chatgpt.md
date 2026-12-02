# GZ463 下弦实星历与交食日期门控
2026-12-02；前驱 728af52e0767af46c079fe6ca4f9990be119256f。
## 原典
实查《宋史》82 https://zh.wikisource.org/wiki/宋史/卷082 L157–158：1186已注16日，1188下弦24日，批评者预言将退23日；奉诏监视而此段未载下弦最终结果，不能列作已证退注。79 https://zh.wikisource.org/wiki/宋史/卷079 L470–473：弦望定小余不满日出分退；月食亏初在日出前亦退；日食亏初日入前朔不进；连续大小月以不超过三大二小为颁历调整原则。
## 实验1：GZ461冻结算法重跑
从研究整理/GZ461_注历进退与1186望日候选_chatgpt.md 提取已存JS，执行run(o)得到346四相。1188十一月注朔儒略11/20；下弦经/定同12/13（廿四），经4.912085106382979h、定9.038924816094507h、日出7.194679386584303h，日月修正S=-32.073204388、L=1001.880536170，定望非本案例（此为下弦）。经相在日出前而定相晚约110.6547min。按定小余不退，错误经相门控退23。未证官方最终注历。
## 实验2：消融与大小月
以下为实际运行JS核心，输入O为上述run(o)结果，非新拟合：
```js
const phase=O.unique.filter(x=>x.phase!==0);
const score=[1,2,3].map(p=>{let a=phase.filter(x=>x.phase===p);return {p,n:a.length,gate:a.filter(x=>x.retreat!==(x.meanHour<x.rise)).length,address:a.filter(x=>x.noteDay!==x.meanDay-(x.meanHour<x.rise?1:0)).length}});
let runs=[];for(let a of O.monthSizes){let p=runs.at(-1);if(p?.size===a.size)p.n++;else runs.push({size:a.size,n:1,date:a.date})}
console.log(score,runs.filter(x=>x.n>(x.size===30?3:2)));
```
实际输出：[{"p":1,"n":86,"gate":37,"address":22},{"p":2,"n":86,"gate":27,"address":21},{"p":3,"n":87,"gate":36,"address":28}]；100/259门控、71/259地址不同。经相仍用定日的日出阈值，系消融而非完整经相替代算法。86个朔间隔最大连续大3、小2，无违规，不任意整形。
## 实验3：月食亏初附加退日
GZ457本影记录e，GZ460实际输出m，GZ461重跑O。实际执行核心：
```js
const gates=m.rows.map(a=>{let b=e.find(x=>x.cat===a.date),p=O.unique.find(x=>x.y===b.y&&x.i===b.i&&x.phase===2);let v=a.v.find(x=>x.sign===1&&Math.abs(x.scale-5640/7290)<1e-8&&x.model==="endpoint");let delta=v.initial-p.rise;return {date:a.date,def:p.def,defHour:p.hour,initial:v.initial,rise:p.rise,base:p.retreat,extra:!p.retreat&&delta<0}});
```
实际输出（目录日期/定日/定时/亏初/日出/原退/新增退）：
1185-4-16/4-16/22.458883/21.143108/5.368865/否/否；
1185-10-10/10-11/6.613635/5.267459/6.493929/否/是；
1186-4-5/4-6/2.135700/.116888/5.546856/是/否；
1186-9-30/9-30/17.490304/15.049244/6.274103/否/否；
1187-3-26/3-26/12.255054/11.085076/5.757661/否/否；
1187-9-19/9-19/21.764873/20.246651/6.039489/否/否；
1189-2-3/2-3/9.798255/6.354561/6.737704/否/是；
1189-7-29/7-29/12.678863/11.328276/5.128421/否/否；
1190-1-23/1-23/17.460912/15.344129/6.904976/否/否；
1190-7-18/7-19/2.050247/.956272/5.002953/是/否。
十例均亏初时刻0..24h，接触为GZ460端点归一候选而非完整古术；结果2原退2新增6不退。
## 实验4：实际Python Swiss Moshier2.10.03
```python
import swisseph as s
from scipy.optimize import brentq
F=s.FLG_MOSEPH
j=s.julday(1188,12,13,0,s.JUL_CAL)
def lon(t,p):return s.calc_ut(t,p,F)[0][0]
t=brentq(lambda t:((lon(t,s.MOON)-lon(t,s.SUN)-270+180)%360)-180,j-1,j+1,xtol=1e-9)
print(s.version,s.revjul(t,s.JUL_CAL),t)
for site in [(120.17,30.25,0),(114.3,34.8,0)]:
    def alt(t,p):
        s.set_topo(*site)
        eq=s.calc_ut(t,p,F|s.FLG_EQUATORIAL|s.FLG_TOPOCTR)[0]
        return s.azalt(t,s.EQU2HOR,site,0,10,eq[:3])[1]
    mid=j-site[0]/360
    rise=brentq(lambda t:alt(t,s.SUN),mid+.2,mid+.4,xtol=1e-9)
    print(site,(t-mid)*24,(rise-mid)*24,(t-rise)*1440,alt(rise,s.MOON),alt(t,s.MOON),alt(t,s.SUN))
    a=s.julday(1184,1,1,0,s.JUL_CAL);b=s.julday(1191,1,1,0,s.JUL_CAL)
    while True:
        flags,tr,attr=s.sol_eclipse_when_loc(a,site,F)
        if tr[0]>=b:break
        print(flags,[s.revjul(tr[i]+site[0]/360,s.JUL_CAL) for i in [1,0,4]],attr[0])
        a=tr[0]+20
```
实际下弦根J2155321.6337644407，儒略12/13 UT3.2103465758264065h。临安当地平太阳时11.221679907/日出6.971485298/差255.011677min；岳台10.830346573/7.165491745/219.891290min。月球日出几何高度54.431051/49.180626，弦时7.462399/11.650900，太阳弦时35.077002/29.361204。地平几何非实际古观测，未拟合。
现代当地日食临安/岳台各2次：1188-08-24首触10.773865/10.172689、最大11.835851/11.197366、末触12.893503/12.236295；1189-02-17首触9.833009/9.430224、最大11.444974/11.013662、末触13.080366/12.649932。实际GZ461匹配两朔候选定时12.407673547/11.207441444，进日阈17.849317395/18，均不进；现代外部负控未产生附加阻断，不能代替古日食预测。
## 状态日志增量与限制
一次整合工具调用连接中断，重读远端未见新提交，拆小提交。原影、古日食全术、历史颁历原件、历元独立核验、临安九服、1059 D→H及旧缺口未闭；CLI/CI/P1–P8 NOT_RUN；E4不升格/E5 OPEN。根状态及research-log此前读取空未覆盖，增量合并于此。GZ464优先定朔干名判大小月、无中气闰月与注朔进退次序，严格分开日干支、时干与历书月日，检索独立早期日时例。