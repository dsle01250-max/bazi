# GZ461 经定注历时间地址及1186退日
前驱 da280c20772c906d39c76acd9c354cf566ae86b9。2026-12-02。实查《宋史》79 https://zh.wikisource.org/wiki/宋史/卷079 L139–169、470–473：经→定朔弦望，日出前弦望退日、月食初亏在日出前亦退，秋分后朔余≥3/4日进日，春分后据日出差三约改阈，日食亏初日入前不进，连续大小月另有限制。83 https://zh.wikisource.org/wiki/宋史/卷083 L135–168 淳熙常数；82 https://zh.wikisource.org/wiki/宋史/卷082 L145–158：1186九月十七定望注十六、八月廿九晨月拟验（未记结果），三家交食误差相对点数，1188晨月实见且孝宗明确合朔申时可兼有晨月。1185三月“月食三更二点，而曆在二更二点”未明确起亏/食甚，不裁事件标签。纪元注历规则迁移淳熙为候选，非已证原术；春秋分按平气、春分后阈值=.75−(.25−日出比例)/3，未加日食门控和大小月序列整形；岳台日出用GZ459代理，未临安修正。日辰历元使用GZ455儒略近冬至匹配干支的锚，未独立锁定古历元。归一四相逐月计算日月修正，定日与注日分别保存，未做独立月食亏初退日（下一步）。月内日序以候选注朔为1，非已恢复颁历月号；1186需查闰月与中气。重用GZ457电子表及已说明规范候选，不宣称逐日率原术。
## 实际V8执行代码
```js
function run(o){
const D=5640n,P=1665525600n,Y=2059974n,F=10000n,T=1554079740n,mod=(x,m)=>(x%m+m)%m,dy=Number(Y)/Number(D),len=dy/24;
const jd=(y,m,d)=>{let a=Math.floor((14-m)/12),b=y+4800-a,c=m+12*a-3;return d+Math.floor((153*c+2)/5)+365*b+Math.floor(b/4)-32083};
function date(j){let y=1183;while(j>=jd(y+1,1,1))y++;let m=1;while(m<12&&j>=jd(y,m+1,1))m++;return `${y}-${m}-${j-jd(y,m,1)+1}`}
const A=[0,7060,12980,17697,21148,23270,24000,23270,21148,17697,12980,7060,0,-7060,-12980,-17697,-21148,-23270,-24000,-23270,-21148,-17697,-12980,-7060,0];
function rise(q){q=(q%dy+dy)%dy;let i=Math.floor(q/len),u=q/len-i;q+=(A[i]+(A[i+1]-A[i])*u)/10000;const lim=91.3109,a=(q%(4*lim)+4*lim)%(4*lim),north=a>=lim&&a<3*lim,x=a<lim?a:a<2*lim?2*lim-a:a<3*lim?a-2*lim:4*lim-a,m=x*(lim-x)/(north?400:517)+x,z=lim-m,decl=z*(2*lim-z)*1000/348856;return (1822.5+(north?-1:1)*decl*3630/239)/7290}
function event(y,i,phase){
const Q=(52421972n+BigInt(y-1176))*Y*F,M=Q-Q%P+BigInt(i)*P+BigInt(phase)*P/4n;
const q=Number(mod(M-Q,Y*F))/Number(D*F),t=Number(M%T)/Number(D*F),j= Math.floor(q/len),u=q-j*len,d=Math.floor(u),v=u-d,r=119/1812;
const rate=Math.abs(o.R[j]===350?250:o.R[j]),next=Math.abs(o.R[(j+1)%24]===350?250:o.R[(j+1)%24]),slope=(next-rate)*r*r,first=rate*r-slope*(1/r-1)/2,S=o.A[j]+Math.sign(o.A[j+1]-o.A[j])*(d*first+slope*d*(d-1)/2+v*(first+slope*d));
let k=Math.floor(t),b=k===14?127:o.B[k],c=k===13?[435,127,4383/5640]:o.C[k],p=t-k,L=b+(Array.isArray(c)?(p<=c[2]?c[0]*p/c[2]:c[0]+c[1]*(p-c[2])/(1-c[2])):c*p/(k===27?3127.974/5640:1));
let n=Number(M/(D*F)),frac=Number(M%(D*F))/Number(D*F),z=frac+(S+L)/Number(D),shift=Math.floor(z),a=z-shift;
let winterNear=jd(y-1,12,15),idx=Number(Q/(D*F)%60n),winter=winterNear+Number(mod(BigInt(idx-(winterNear+49)%60+30),60n))-30;
let mday=winter+Number(M/(D*F)-Q/(D*F)),dday=mday+shift,e=rise(q-frac+shift+.5),qNoon=(q-frac+shift+.5+dy)%dy,threshold=qNoon<dy/4||qNoon>=3*dy/4?.75:.75-(.25-e)/3;
let advance=phase===0&&a>=threshold,retreat=phase!==0&&a<e;
let note=dday+(advance?1:0)-(retreat?1:0);
return {y,i,phase,q,t,S,L,meanDay:mday,mean:date(mday),meanHour:frac*24,defDay:dday,def:date(dday),hour:a*24,rise:e*24,threshold:threshold*24,advance,retreat,noteDay:note,note:date(note),shift};
}
let rows=[];for(let y=1184;y<=1190;y++)for(let i=0;i<14;i++)for(let p=0;p<4;p++)rows.push(event(y,i,p));
const unique=[...new Map(rows.filter(a=>a.meanDay>=jd(1184,1,1)&&a.meanDay<jd(1191,1,1)).map(a=>[`${a.meanDay}:${a.phase}`,a])).values()].sort((a,b)=>a.meanDay-b.meanDay);
const newmoons=unique.filter(a=>a.phase===0),counts=[0,1,2,3].map(p=>{let a=unique.filter(x=>x.phase===p);return {p,n:a.length,defChanged:a.filter(x=>x.shift!==0).length,noteAdvance:a.filter(x=>x.advance).length,noteRetreat:a.filter(x=>x.retreat).length,meanNoteChanged:a.filter(x=>x.noteDay!==x.meanDay).length}});
const focus=unique.filter(a=>a.y===1186&&a.i>=9&&a.i<=12).map(a=>{let prev=newmoons.filter(x=>x.noteDay<=a.noteDay).at(-1);return {...a,dayOfMonth:a.noteDay-prev.noteDay+1,defDayOfMonth:a.defDay-prev.noteDay+1,monthStart:prev.note}});
const monthSizes=newmoons.slice(0,-1).map((a,i)=>({date:a.note,size:newmoons[i+1].noteDay-a.noteDay,defSize:newmoons[i+1].defDay-a.defDay}));
return {counts,focus,monthSizes,invalid:monthSizes.filter(x=>x.size!==29&&x.size!==30),n:unique.length,unique};
}
const o={"A":[0,298,548,747,892,982,1013,982,892,747,548,298,0,-298,-548,-747,-892,-982,-1013,-982,-892,-747,-548,-298,0],"R":[298,250,199,145,90,31,-31,-90,-145,-199,-250,-298,-298,-250,-199,-145,-90,-31,31,90,145,199,350,298],"B":[0,-553,-1059,-1502,-1860,-2122,-2274,-2316,-2249,-2071,-1793,-1413,-953,-435,-127,671,1169,1595,1928,2164,2292,2308,2215,2017,1717,1320,848,316,0],"C":[-553,-506,-443,-358,-262,-152,[-46,4,0.8884751773049645],67,178,278,380,460,518,[435,227,0.777127659574468],544,498,426,333,236,127,[29,-12,0.6657801418439716],-93,-198,-300,-397,-472,-532,-316]};
console.log(JSON.stringify(run(o),null,2));
```
## 实际输出（全域汇总、1186焦点、月长异常；全域逐相可由代码复算）
```json
{
  "n": 346,
  "counts": [
    {
      "p": 0,
      "n": 87,
      "defChanged": 24,
      "noteAdvance": 26,
      "noteRetreat": 0,
      "meanNoteChanged": 32
    },
    {
      "p": 1,
      "n": 86,
      "defChanged": 31,
      "noteAdvance": 0,
      "noteRetreat": 21,
      "meanNoteChanged": 26
    },
    {
      "p": 2,
      "n": 86,
      "defChanged": 20,
      "noteAdvance": 0,
      "noteRetreat": 20,
      "meanNoteChanged": 32
    },
    {
      "p": 3,
      "n": 87,
      "defChanged": 18,
      "noteAdvance": 0,
      "noteRetreat": 24,
      "meanNoteChanged": 28
    }
  ],
  "focus": [
    {
      "y": 1186,
      "i": 9,
      "phase": 0,
      "q": 245.09578723404255,
      "t": 3.307513829787234,
      "S": -904.2007983816486,
      "L": -1612.0899510638299,
      "meanDay": 2154473,
      "mean": "1186-8-17",
      "meanHour": 4.801021276595745,
      "defDay": 2154472,
      "def": "1186-8-16",
      "hour": 18.093401066189454,
      "rise": 5.3988030110174,
      "threshold": 17.799601003672464,
      "advance": true,
      "retreat": false,
      "noteDay": 2154473,
      "note": "1186-8-17",
      "shift": -1,
      "dayOfMonth": 1,
      "defDayOfMonth": 0,
      "monthStart": "1186-8-17"
    },
    {
      "y": 1186,
      "i": 9,
      "phase": 1,
      "q": 252.47843617021277,
      "t": 10.690162765957448,
      "S": -952.2273557763791,
      "L": -1530.7381489361699,
      "meanDay": 2154480,
      "mean": "1186-8-24",
      "meanHour": 13.98459574468085,
      "defDay": 2154480,
      "def": "1186-8-24",
      "hour": 3.4187850863295792,
      "rise": 5.538700263397484,
      "threshold": 17.846233421132496,
      "advance": false,
      "retreat": true,
      "noteDay": 2154479,
      "note": "1186-8-23",
      "shift": 0,
      "dayOfMonth": 7,
      "defDayOfMonth": 8,
      "monthStart": "1186-8-17"
    },
    {
      "y": 1186,
      "i": 9,
      "phase": 2,
      "q": 259.861085106383,
      "t": 18.07281170212766,
      "S": -984.3348527576206,
      "L": 1945.1835617021275,
      "meanDay": 2154487,
      "mean": "1186-8-31",
      "meanHour": 23.168170212765958,
      "defDay": 2154488,
      "def": "1186-9-1",
      "hour": 3.2568881231681157,
      "rise": 5.686666118713917,
      "threshold": 17.89555537290464,
      "advance": false,
      "retreat": true,
      "noteDay": 2154487,
      "note": "1186-8-31",
      "shift": 1,
      "dayOfMonth": 15,
      "defDayOfMonth": 16,
      "monthStart": "1186-8-17"
    },
    {
      "y": 1186,
      "i": 9,
      "phase": 3,
      "q": 267.24373404255317,
      "t": 25.455460638297872,
      "S": -999.3649807518435,
      "L": 1105.0225787234044,
      "meanDay": 2154495,
      "mean": "1186-9-8",
      "meanHour": 8.351744680851064,
      "defDay": 2154495,
      "def": "1186-9-8",
      "hour": 8.801351480730046,
      "rise": 5.8220796547387845,
      "threshold": 17.94069321824626,
      "advance": false,
      "retreat": false,
      "noteDay": 2154495,
      "note": "1186-9-8",
      "shift": 0,
      "dayOfMonth": 23,
      "defDayOfMonth": 23,
      "monthStart": "1186-8-17"
    },
    {
      "y": 1186,
      "i": 10,
      "phase": 0,
      "q": 274.6263829787234,
      "t": 5.283504255319149,
      "S": -1012.8434088948629,
      "L": -2165.0926468085104,
      "meanDay": 2154502,
      "mean": "1186-9-15",
      "meanHour": 17.53531914893617,
      "defDay": 2154502,
      "def": "1186-9-15",
      "hour": 4.012186997006922,
      "rise": 5.960996172366872,
      "threshold": 18,
      "advance": false,
      "retreat": false,
      "noteDay": 2154502,
      "note": "1186-9-15",
      "shift": 0,
      "dayOfMonth": 1,
      "defDayOfMonth": 1,
      "monthStart": "1186-9-15"
    },
    {
      "y": 1186,
      "i": 10,
      "phase": 1,
      "q": 282.0090319148936,
      "t": 12.666153191489363,
      "S": -1003.8964191125222,
      "L": -607.9326468085102,
      "meanDay": 2154510,
      "mean": "1186-9-23",
      "meanHour": 2.7188936170212767,
      "defDay": 2154509,
      "def": "1186-9-22",
      "hour": 19.860046527995607,
      "rise": 6.10862268604107,
      "threshold": 18,
      "advance": false,
      "retreat": false,
      "noteDay": 2154509,
      "note": "1186-9-22",
      "shift": -1,
      "dayOfMonth": 8,
      "defDayOfMonth": 8,
      "monthStart": "1186-9-15"
    },
    {
      "y": 1186,
      "i": 10,
      "phase": 2,
      "q": 289.3916808510638,
      "t": 20.048802127659574,
      "S": -980.9843907857477,
      "L": 2294.12571930759,
      "meanDay": 2154517,
      "mean": "1186-9-30",
      "meanHour": 11.902468085106383,
      "defDay": 2154517,
      "def": "1186-9-30",
      "hour": 17.49030352562486,
      "rise": 6.2741029280050284,
      "threshold": 18,
      "advance": false,
      "retreat": false,
      "noteDay": 2154517,
      "note": "1186-9-30",
      "shift": 0,
      "dayOfMonth": 16,
      "defDayOfMonth": 16,
      "monthStart": "1186-9-15"
    },
    {
      "y": 1186,
      "i": 10,
      "phase": 3,
      "q": 296.774329787234,
      "t": 27.431451063829787,
      "S": -943.789875918549,
      "L": 70.17016126093142,
      "meanDay": 2154524,
      "mean": "1186-10-7",
      "meanHour": 21.08604255319149,
      "defDay": 2154524,
      "def": "1186-10-7",
      "hour": 17.368511852520776,
      "rise": 6.413227119463928,
      "threshold": 18,
      "advance": false,
      "retreat": false,
      "noteDay": 2154524,
      "note": "1186-10-7",
      "shift": 0,
      "dayOfMonth": 23,
      "defDayOfMonth": 23,
      "monthStart": "1186-9-15"
    },
    {
      "y": 1186,
      "i": 11,
      "phase": 0,
      "q": 304.1569787234043,
      "t": 7.259494680851064,
      "S": -893.699730622782,
      "L": -2298.6138563829786,
      "meanDay": 2154532,
      "mean": "1186-10-15",
      "meanHour": 6.269617021276596,
      "defDay": 2154531,
      "def": "1186-10-14",
      "hour": 16.685303885081872,
      "rise": 6.5447338226206995,
      "threshold": 18,
      "advance": false,
      "retreat": false,
      "noteDay": 2154531,
      "note": "1186-10-14",
      "shift": -1,
      "dayOfMonth": 1,
      "defDayOfMonth": 1,
      "monthStart": "1186-10-14"
    },
    {
      "y": 1186,
      "i": 11,
      "phase": 1,
      "q": 311.5396276595745,
      "t": 14.642143617021276,
      "S": -830.433939588384,
      "L": 476.326127659574,
      "meanDay": 2154539,
      "mean": "1186-10-22",
      "meanHour": 15.453191489361704,
      "defDay": 2154539,
      "def": "1186-10-22",
      "hour": 13.946349736473149,
      "rise": 6.685309476181583,
      "threshold": 18,
      "advance": false,
      "retreat": false,
      "noteDay": 2154539,
      "note": "1186-10-22",
      "shift": 0,
      "dayOfMonth": 9,
      "defDayOfMonth": 9,
      "monthStart": "1186-10-14"
    },
    {
      "y": 1186,
      "i": 11,
      "phase": 2,
      "q": 318.9222765957447,
      "t": 22.02479255319149,
      "S": -754.5349679996461,
      "L": 2210.091074468085,
      "meanDay": 2154547,
      "mean": "1186-10-30",
      "meanHour": 0.6367659574468085,
      "defDay": 2154547,
      "def": "1186-10-30",
      "hour": 6.830621729652931,
      "rise": 6.812748448010222,
      "threshold": 18,
      "advance": false,
      "retreat": false,
      "noteDay": 2154547,
      "note": "1186-10-30",
      "shift": 0,
      "dayOfMonth": 17,
      "defDayOfMonth": 17,
      "monthStart": "1186-10-14"
    },
    {
      "y": 1186,
      "i": 11,
      "phase": 3,
      "q": 326.3049255319149,
      "t": 1.852836170212766,
      "S": -665.4830017115233,
      "L": -984.5351021276597,
      "meanDay": 2154554,
      "mean": "1186-11-6",
      "meanHour": 9.820340425531915,
      "defDay": 2154554,
      "def": "1186-11-6",
      "hour": 2.7989867921736895,
      "rise": 6.912694504494208,
      "threshold": 18,
      "advance": false,
      "retreat": true,
      "noteDay": 2154553,
      "note": "1186-11-5",
      "shift": 0,
      "dayOfMonth": 23,
      "defDayOfMonth": 24,
      "monthStart": "1186-10-14"
    },
    {
      "y": 1186,
      "i": 12,
      "phase": 0,
      "q": 333.68757446808513,
      "t": 9.23548510638298,
      "S": -564.4735360965191,
      "L": -2005.5351404255316,
      "meanDay": 2154561,
      "mean": "1186-11-13",
      "meanHour": 19.003914893617022,
      "defDay": 2154561,
      "def": "1186-11-13",
      "hour": 8.067707759480633,
      "rise": 6.999681444250625,
      "threshold": 18,
      "advance": false,
      "retreat": false,
      "noteDay": 2154561,
      "note": "1186-11-13",
      "shift": 0,
      "dayOfMonth": 1,
      "defDayOfMonth": 1,
      "monthStart": "1186-11-13"
    },
    {
      "y": 1186,
      "i": 12,
      "phase": 1,
      "q": 341.07022340425533,
      "t": 16.61813404255319,
      "S": -450.95391005309284,
      "L": 1432.3251021276592,
      "meanDay": 2154569,
      "mean": "1186-11-21",
      "meanHour": 4.187489361702128,
      "defDay": 2154569,
      "def": "1186-11-21",
      "hour": 8.363536987551347,
      "rise": 7.081990692563487,
      "threshold": 18,
      "advance": false,
      "retreat": false,
      "noteDay": 2154569,
      "note": "1186-11-21",
      "shift": 0,
      "dayOfMonth": 9,
      "defDayOfMonth": 9,
      "monthStart": "1186-11-13"
    },
    {
      "y": 1186,
      "i": 12,
      "phase": 2,
      "q": 348.45287234042553,
      "t": 24.000782978723404,
      "S": -326.1609997835112,
      "L": 1716.6891574468086,
      "meanDay": 2154576,
      "mean": "1186-11-28",
      "meanHour": 13.371063829787234,
      "defDay": 2154576,
      "def": "1186-11-28",
      "hour": 19.288204926226797,
      "rise": 7.136993068519215,
      "threshold": 18,
      "advance": false,
      "retreat": false,
      "noteDay": 2154576,
      "note": "1186-11-28",
      "shift": 0,
      "dayOfMonth": 16,
      "defDayOfMonth": 16,
      "monthStart": "1186-11-13"
    },
    {
      "y": 1186,
      "i": 12,
      "phase": 3,
      "q": 355.8355212765957,
      "t": 3.828826595744681,
      "S": -184.2869813360103,
      "L": -1798.7199212765959,
      "meanDay": 2154583,
      "mean": "1186-12-5",
      "meanHour": 22.55463829787234,
      "defDay": 2154583,
      "def": "1186-12-5",
      "hour": 14.116311052712314,
      "rise": 7.174701604386893,
      "threshold": 18,
      "advance": false,
      "retreat": false,
      "noteDay": 2154583,
      "note": "1186-12-5",
      "shift": 0,
      "dayOfMonth": 23,
      "defDayOfMonth": 23,
      "monthStart": "1186-11-13"
    }
  ],
  "invalid": [],
  "monthSizes": [
    {
      "date": "1184-1-15",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1184-2-14",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1184-3-14",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1184-4-13",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1184-5-12",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1184-6-10",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1184-7-10",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1184-8-8",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1184-9-7",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1184-10-6",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1184-11-5",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1184-12-5",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1185-1-4",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1185-2-2",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1185-3-4",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1185-4-2",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1185-5-2",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1185-5-31",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1185-6-29",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1185-7-29",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1185-8-27",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1185-9-26",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1185-10-25",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1185-11-24",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1185-12-24",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1186-1-23",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1186-2-21",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1186-3-23",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1186-4-21",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1186-5-21",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1186-6-19",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1186-7-18",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1186-8-17",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1186-9-15",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1186-10-14",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1186-11-13",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1186-12-13",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1187-1-12",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1187-2-10",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1187-3-12",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1187-4-11",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1187-5-10",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1187-6-9",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1187-7-8",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1187-8-6",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1187-9-5",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1187-10-4",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1187-11-2",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1187-12-2",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1188-1-1",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1188-1-30",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1188-2-29",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1188-3-30",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1188-4-29",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1188-5-28",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1188-6-27",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1188-7-26",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1188-8-24",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1188-9-23",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1188-10-22",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1188-11-20",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1188-12-20",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1189-1-19",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1189-2-17",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1189-3-19",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1189-4-18",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1189-5-17",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1189-6-16",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1189-7-15",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1189-8-14",
      "size": 29,
      "defSize": 29
    },
    {
      "date": "1189-9-12",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1189-10-12",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1189-11-10",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1189-12-10",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1190-1-8",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1190-2-7",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1190-3-8",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1190-4-7",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1190-5-6",
      "size": 30,
      "defSize": 30
    },
    {
      "date": "1190-6-5",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1190-7-5",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1190-8-3",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1190-9-2",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1190-10-1",
      "size": 30,
      "defSize": 29
    },
    {
      "date": "1190-10-31",
      "size": 29,
      "defSize": 30
    },
    {
      "date": "1190-11-29",
      "size": 30,
      "defSize": 29
    }
  ]
}
```
原影、临安九服、朔日食门控、望食初亏门控、历史年月名、绝对历元、独立CLI/CI/P1–P8 NOT_RUN；E4不升格/E5 OPEN，旧缺口保留；根状态/日志先前读取空不覆盖，增量合并本文件。