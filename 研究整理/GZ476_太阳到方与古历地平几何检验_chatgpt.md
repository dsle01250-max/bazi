# GZ476 太阳到方、赤道时刻及古历几何留出
2026-12-02；前驱 b4e0d1ccb7a6c85dede245a25764834a3ea9cda6。
## 本轮可实际复查的网页证据
识典《协纪辨方书》卷34用时法 https://www.shidianguji.com/book/SK1619/chapter/1l9lm1detnuof L27–35（实际web返回turn816098view0）明确赤道时刻与地平山向不同，北极下两者坐标合；每方15度，子正午正中心，时位中四刻、八干四维跨前后各二刻；京师天顶距北极50°05′，太阳夏至去极66°30′，午方边界7°30′，所得时角2°26′，换时10分，午初三刻五分至午正初刻十分（96刻/日、15分/刻）。另维基全览2搜索同段 https://zh.wikisource.org/zh-hans/钦定协纪辨方书_(四库全书本)/全览2 。原文“巳交午”为电子转录异读，应为丙午边界的几何意义，保留原读不据模型改原字。PDF国图第22册 https://upload.wikimedia.org/wikipedia/commons/a/a5/NLC892-GBZX0301011955-285036_%E6%AC%BD%E5%AE%9A%E5%8D%94%E7%B4%80%E8%BE%A8%E6%96%B9%E6%9B%B8_%E4%B8%89%E5%8D%81%E5%85%AD%E5%8D%B7_%E7%AC%AC22%E5%86%8A.pdf#page=45 web可读机器文字L1365–1390，但截图44、46均返回URL不可访问（turn697373view0/1），没有声称查看到方表格原影或全部数值。PDF机器识别去极角与识典不同，非原影证据。
识典卷12气候 https://www.shidianguji.com/book/SK1619/chapter/1l9llruztf1ur L52–53京师纬度39°55′及每月中气过宫、月建视节气斗杓、月将视中气太阳；L54–271昼夜刻分，L273–312出入方位，L313–339朦影定义地平下18°及各节气刻分（实际web返回turn631426view0）。本轮手录24节气三种数值，按96刻/日、15分钟/刻，方位用角分正北为正。夏至昼59刻5分（890min）卷35推测时刻异作59刻7分（892min），https://www.deeporacle.ai/zh-TW/dianji/xieji-bianfang-shu/165-qin-ding-xie-ji-bian-fang-shu-juan-san-shi-si L14–15（实际web返回turn816098view1），保留异表不拼合。朦影按日出前或日入后单侧时长算，非全天明亮时长。卷12原文定义−18°，并称48°30′以上夏至夜半尚有光，不自动认定天乙阴阳门槛即−18°。
## 实验定义
参数冻结φ=39°55′,ε=23°30′，均来自卷34。时角H，赤纬δ=asin(sinε sinλ)，地平高度a；sin a=sinφ sinδ+cosφ cosδ cosH；正南起向西A=atan2(sinH,sinφ cosH−cosφ tanδ)，近中天边界A=7.5°求H。全天候选均匀时位以午中H=0、子中H=180，地平方位15°分箱，以正北0°顺时针。日出方位偏东南北角=asin(sinδ/cosφ)；单侧朦影=4(H_-18−H_0)分钟。卷12三类表属同一著作不同章节的数值检验，不称独立历史观测。计算时对每节气固定赤纬、每分钟采样；太阳在地平以下的方位只作数学负控，不能当可见到方。不同纬度午中太阳可能在北或过天顶，正南边界公式仅限p>d且近中天，过天顶不定义方位；不延拓南向公式。实际V8代码和输出如下。
```js
function run(){
 const rad=Math.PI/180,phi=39+55/60,eps=23.5,deg=x=>x/rad,m=(x,n)=>(x%n+n)%n;
 const terms="春分 清明 谷雨 立夏 小满 芒种 夏至 小暑 大暑 立秋 处暑 白露 秋分 寒露 霜降 立冬 小雪 大雪 冬至 小寒 大寒 立春 雨水 惊蛰".split(" ");
 const day=[720,760,798,834,864,884,890,884,864,834,798,760,720,680,642,606,576,556,550,556,576,606,642,680];
 const az=[0,464,903,1293,1605,1808,1878,1808,1605,1293,903,464,0,-464,-903,-1293,-1605,-1808,-1878,-1808,-1605,-1293,-903,-464];
 const twilight=[95,98,103,110,118,125,129,125,118,110,103,98,95,94,95,97,100,102,102,102,100,97,95,94];
 const dec=lam=>Math.asin(Math.sin(eps*rad)*Math.sin(lam*rad));
 const hourAngle=(d,alt,p=phi)=>Math.acos(Math.max(-1,Math.min(1,(Math.sin(alt*rad)-Math.sin(p*rad)*Math.sin(d))/(Math.cos(p*rad)*Math.cos(d)))));
 const rows=terms.map((q,i)=>{let d=dec(i*15),H=hourAngle(d,0),Ht=hourAngle(d,-18),dl=8*deg(H),a=60*deg(Math.asin(Math.sin(d)/Math.cos(phi*rad))),tw=4*deg(Ht-H);return {q,lambda:i*15,dec:deg(d),dayObs:day[i],dayPred:dl,dayErr:dl-day[i],azObs:az[i],azPred:a,azErr:a-az[i],twObs:twilight[i],twPred:tw,twErr:tw-twilight[i]}})
 const stats=k=>({mae:rows.reduce((s,x)=>s+Math.abs(x[k+"Err"]),0)/24,max:Math.max(...rows.map(x=>Math.abs(x[k+"Err"]))),within1:rows.filter(x=>Math.abs(x[k+"Err"])<=1).length});
 const HfromA=(a,p,d)=>{let t=Math.tan(a*rad);return deg(Math.atan(t*Math.sin(p*rad))-Math.asin(t*Math.cos(p*rad)*Math.tan(d*rad)/Math.hypot(1,t*Math.sin(p*rad))))};
 const noon=[0,20,23.5,30.25,34.8,phi,55,89.999].flatMap(p=>[-eps,0,eps].map(d=>{let above=p>d;let h=above?HfromA(7.5,p,d):null;return {p,d,southAtNoon:above,angle:h,halfMinutes:h===null?null:4*h,span:h===null?null:8*h}}));
 function azAt(H,p,d){return m(180+deg(Math.atan2(Math.sin(H*rad),Math.sin(p*rad)*Math.cos(H*rad)-Math.cos(p*rad)*Math.tan(d*rad))),360)}
 const grid=[];for(let i=0;i<24;i++){let d=deg(dec(i*15));let sum=0,count=0,all=0;for(let k=0;k<1440;k++){let H=(k-720)/4,alt=deg(Math.asin(Math.sin(phi*rad)*Math.sin(d*rad)+Math.cos(phi*rad)*Math.cos(d*rad)*Math.cos(H*rad))),a=azAt(H,phi,d),label=m(Math.floor((a+7.5)/15),24),t=m(Math.floor((H+180+7.5)/15),24);if(label===t)all++;if(alt>=0){count++;if(label===t)sum++;}}grid.push({q:terms[i],visibleSamples:count,match:sum,allMatch:all,visiblePct:sum/count})}
 const ex=HfromA(7.5,phi,eps);
 return {phi,eps,rows,stats:{day:stats("day"),az:stats("az"),tw:stats("tw")},example:{H:ex,Hminutes:ex*60,HtimeMin:4*ex,oldHminutes:146,residualArcMin:ex*60-146,rounded:Math.round(4*ex),span:8*ex,oldSpan:20},noon,grid,visible:{n:grid.reduce((s,x)=>s+x.visibleSamples,0),match:grid.reduce((s,x)=>s+x.match,0),allMatch:grid.reduce((s,x)=>s+x.allMatch,0)}};
}
console.log(JSON.stringify(run(),null,2))
```
```json
{
 "phi": 39.916666666666664,
 "eps": 23.5,
 "rows": [
  {
   "q": "春分",
   "lambda": 0,
   "dec": 0,
   "dayObs": 720,
   "dayPred": 720,
   "dayErr": 0,
   "azObs": 0,
   "azPred": 0,
   "azErr": 0,
   "twObs": 95,
   "twPred": 95.03882755782278,
   "twErr": 0.0388275578227848
  },
  {
   "q": "清明",
   "lambda": 15,
   "dec": 5.923692706447945,
   "dayObs": 760,
   "dayPred": 759.8392468032433,
   "dayErr": -0.16075319675667288,
   "azObs": 464,
   "azPred": 463.98713839122195,
   "azErr": -0.012861608778052869,
   "twObs": 98,
   "twPred": 97.93492048295911,
   "twErr": -0.06507951704088555
  },
  {
   "q": "谷雨",
   "lambda": 30,
   "dec": 11.500385902105348,
   "dayObs": 798,
   "dayPred": 798.4044082690702,
   "dayErr": 0.4044082690702453,
   "azObs": 903,
   "azPred": 904.0185991637313,
   "azErr": 1.0185991637313236,
   "twObs": 103,
   "twPred": 102.98714362790005,
   "twErr": -0.012856372099946611
  },
  {
   "q": "立夏",
   "lambda": 45,
   "dec": 16.377109275449644,
   "dayObs": 834,
   "dayPred": 833.8654263705076,
   "dayErr": -0.1345736294923654,
   "azObs": 1293,
   "azPred": 1294.142015789064,
   "azErr": 1.1420157890640894,
   "twObs": 110,
   "twPred": 110.04491378988646,
   "twErr": 0.04491378988646488
  },
  {
   "q": "小满",
   "lambda": 60,
   "dec": 20.20174755482526,
   "dayObs": 864,
   "dayPred": 863.4360959398787,
   "dayErr": -0.563904060121331,
   "azObs": 1605,
   "azPred": 1605.5570883673745,
   "azErr": 0.5570883673744902,
   "twObs": 118,
   "twPred": 118.24170398060207,
   "twErr": 0.2417039806020682
  },
  {
   "q": "芒种",
   "lambda": 75,
   "dec": 22.653799270369912,
   "dayObs": 884,
   "dayPred": 883.4949362024948,
   "dayErr": -0.5050637975051586,
   "azObs": 1808,
   "azPred": 1808.663832018581,
   "azErr": 0.6638320185809334,
   "twObs": 125,
   "twPred": 125.41654727668148,
   "twErr": 0.4165472766814844
  },
  {
   "q": "夏至",
   "lambda": 90,
   "dec": 23.5,
   "dayObs": 890,
   "dayPred": 890.6574798507841,
   "dayErr": 0.6574798507840569,
   "azObs": 1878,
   "azPred": 1879.5165358835093,
   "azErr": 1.5165358835092775,
   "twObs": 129,
   "twPred": 128.3857290845037,
   "twErr": -0.6142709154962915
  },
  {
   "q": "小暑",
   "lambda": 105,
   "dec": 22.653799270369912,
   "dayObs": 884,
   "dayPred": 883.4949362024948,
   "dayErr": -0.5050637975051586,
   "azObs": 1808,
   "azPred": 1808.663832018581,
   "azErr": 0.6638320185809334,
   "twObs": 125,
   "twPred": 125.41654727668148,
   "twErr": 0.4165472766814844
  },
  {
   "q": "大暑",
   "lambda": 120,
   "dec": 20.201747554825264,
   "dayObs": 864,
   "dayPred": 863.4360959398788,
   "dayErr": -0.5639040601212173,
   "azObs": 1605,
   "azPred": 1605.5570883673745,
   "azErr": 0.5570883673744902,
   "twObs": 118,
   "twPred": 118.24170398060201,
   "twErr": 0.24170398060201137
  },
  {
   "q": "立秋",
   "lambda": 135,
   "dec": 16.377109275449648,
   "dayObs": 834,
   "dayPred": 833.8654263705076,
   "dayErr": -0.1345736294923654,
   "azObs": 1293,
   "azPred": 1294.1420157890643,
   "azErr": 1.1420157890643168,
   "twObs": 110,
   "twPred": 110.04491378988646,
   "twErr": 0.04491378988646488
  },
  {
   "q": "处暑",
   "lambda": 150,
   "dec": 11.500385902105348,
   "dayObs": 798,
   "dayPred": 798.4044082690702,
   "dayErr": 0.4044082690702453,
   "azObs": 903,
   "azPred": 904.0185991637313,
   "azErr": 1.0185991637313236,
   "twObs": 103,
   "twPred": 102.98714362790005,
   "twErr": -0.012856372099946611
  },
  {
   "q": "白露",
   "lambda": 165,
   "dec": 5.9236927064479525,
   "dayObs": 760,
   "dayPred": 759.8392468032434,
   "dayErr": -0.1607531967565592,
   "azObs": 464,
   "azPred": 463.9871383912225,
   "azErr": -0.012861608777484435,
   "twObs": 98,
   "twPred": 97.93492048295906,
   "twErr": -0.06507951704094239
  },
  {
   "q": "秋分",
   "lambda": 180,
   "dec": 2.797906299709899e-15,
   "dayObs": 720,
   "dayPred": 720,
   "dayErr": 0,
   "azObs": 0,
   "azPred": 2.1887754557080822e-13,
   "azErr": 2.1887754557080822e-13,
   "twObs": 95,
   "twPred": 95.03882755782284,
   "twErr": 0.03882755782284164
  },
  {
   "q": "寒露",
   "lambda": 195,
   "dec": -5.923692706447947,
   "dayObs": 680,
   "dayPred": 680.1607531967567,
   "dayErr": 0.16075319675667288,
   "azObs": -464,
   "azPred": -463.9871383912222,
   "azErr": 0.012861608777825495,
   "twObs": 94,
   "twPred": 94.1501418524129,
   "twErr": 0.1501418524129008
  },
  {
   "q": "霜降",
   "lambda": 210,
   "dec": -11.500385902105352,
   "dayObs": 642,
   "dayPred": 641.5955917309298,
   "dayErr": -0.4044082690702453,
   "azObs": -903,
   "azPred": -904.0185991637316,
   "azErr": -1.018599163731551,
   "twObs": 95,
   "twPred": 94.96970004674137,
   "twErr": -0.030299953258634105
  },
  {
   "q": "立冬",
   "lambda": 225,
   "dec": -16.377109275449644,
   "dayObs": 606,
   "dayPred": 606.1345736294924,
   "dayErr": 0.1345736294923654,
   "azObs": -1293,
   "azPred": -1294.142015789064,
   "azErr": -1.1420157890640894,
   "twObs": 97,
   "twPred": 97.03120591981913,
   "twErr": 0.031205919819129235
  },
  {
   "q": "小雪",
   "lambda": 240,
   "dec": -20.201747554825257,
   "dayObs": 576,
   "dayPred": 576.5639040601212,
   "dayErr": 0.5639040601212173,
   "azObs": -1605,
   "azPred": -1605.5570883673743,
   "azErr": -0.5570883673742628,
   "twObs": 100,
   "twPred": 99.62473886026368,
   "twErr": -0.3752611397363239
  },
  {
   "q": "大雪",
   "lambda": 255,
   "dec": -22.653799270369912,
   "dayObs": 556,
   "dayPred": 556.5050637975052,
   "dayErr": 0.5050637975051586,
   "azObs": -1808,
   "azPred": -1808.663832018581,
   "azErr": -0.6638320185809334,
   "twObs": 102,
   "twPred": 101.8058812213516,
   "twErr": -0.1941187786484022
  },
  {
   "q": "冬至",
   "lambda": 270,
   "dec": -23.5,
   "dayObs": 550,
   "dayPred": 549.3425201492158,
   "dayErr": -0.6574798507841706,
   "azObs": -1878,
   "azPred": -1879.5165358835093,
   "azErr": -1.5165358835092775,
   "twObs": 102,
   "twPred": 102.66373831624911,
   "twErr": 0.6637383162491091
  },
  {
   "q": "小寒",
   "lambda": 285,
   "dec": -22.65379927036992,
   "dayObs": 556,
   "dayPred": 556.505063797505,
   "dayErr": 0.5050637975050449,
   "azObs": -1808,
   "azPred": -1808.6638320185812,
   "azErr": -0.6638320185811608,
   "twObs": 102,
   "twPred": 101.8058812213516,
   "twErr": -0.1941187786484022
  },
  {
   "q": "大寒",
   "lambda": 300,
   "dec": -20.20174755482526,
   "dayObs": 576,
   "dayPred": 576.5639040601212,
   "dayErr": 0.5639040601212173,
   "azObs": -1605,
   "azPred": -1605.5570883673745,
   "azErr": -0.5570883673744902,
   "twObs": 100,
   "twPred": 99.62473886026368,
   "twErr": -0.3752611397363239
  },
  {
   "q": "立春",
   "lambda": 315,
   "dec": -16.37710927544965,
   "dayObs": 606,
   "dayPred": 606.1345736294924,
   "dayErr": 0.1345736294923654,
   "azObs": -1293,
   "azPred": -1294.1420157890645,
   "azErr": -1.1420157890645442,
   "twObs": 97,
   "twPred": 97.03120591981913,
   "twErr": 0.031205919819129235
  },
  {
   "q": "雨水",
   "lambda": 330,
   "dec": -11.500385902105359,
   "dayObs": 642,
   "dayPred": 641.5955917309298,
   "dayErr": -0.4044082690702453,
   "azObs": -903,
   "azPred": -904.0185991637322,
   "azErr": -1.0185991637322331,
   "twObs": 95,
   "twPred": 94.96970004674131,
   "twErr": -0.030299953258690948
  },
  {
   "q": "惊蛰",
   "lambda": 345,
   "dec": -5.9236927064479445,
   "dayObs": 680,
   "dayPred": 680.1607531967567,
   "dayErr": 0.16075319675667288,
   "azObs": -464,
   "azPred": -463.98713839122195,
   "azErr": 0.012861608778052869,
   "twObs": 94,
   "twPred": 94.1501418524129,
   "twErr": 0.1501418524129008
  }
 ],
 "stats": {
  "day": {
   "mae": 0.3495738130562813,
   "max": 0.6574798507841706,
   "within1": 24
  },
  "az": {
   "mae": 0.6921108148806399,
   "max": 1.5165358835092775,
   "within1": 14
  },
  "tw": {
   "mae": 0.18666339615681515,
   "max": 0.6637383162491091,
   "within1": 24
  }
 },
 "example": {
  "H": 2.3213132628911772,
  "Hminutes": 139.27879577347062,
  "HtimeMin": 9.285253051564709,
  "oldHminutes": 146,
  "residualArcMin": -6.72120422652938,
  "rounded": 9,
  "span": 18.570506103129418,
  "oldSpan": 20
 },
 "noon": [
  {
   "p": 0,
   "d": -23.5,
   "southAtNoon": true,
   "angle": 3.281641276019611,
   "halfMinutes": 13.126565104078445,
   "span": 26.25313020815689
  },
  {
   "p": 0,
   "d": 0,
   "southAtNoon": false,
   "angle": null,
   "halfMinutes": null,
   "span": null
  },
  {
   "p": 0,
   "d": 23.5,
   "southAtNoon": false,
   "angle": null,
   "halfMinutes": null,
   "span": null
  },
  {
   "p": 20,
   "d": -23.5,
   "southAtNoon": true,
   "angle": 5.658574212496215,
   "halfMinutes": 22.63429684998486,
   "span": 45.26859369996972
  },
  {
   "p": 20,
   "d": 0,
   "southAtNoon": true,
   "angle": 2.5781617804621,
   "halfMinutes": 10.3126471218484,
   "span": 20.6252942436968
  },
  {
   "p": 20,
   "d": 23.5,
   "southAtNoon": false,
   "angle": null,
   "halfMinutes": null,
   "span": null
  },
  {
   "p": 23.5,
   "d": -23.5,
   "southAtNoon": true,
   "angle": 6.010117134084563,
   "halfMinutes": 24.040468536338253,
   "span": 48.080937072676505
  },
  {
   "p": 23.5,
   "d": 0,
   "southAtNoon": true,
   "angle": 3.0050585670422816,
   "halfMinutes": 12.020234268169126,
   "span": 24.040468536338253
  },
  {
   "p": 23.5,
   "d": 23.5,
   "southAtNoon": false,
   "angle": null,
   "halfMinutes": null,
   "span": null
  },
  {
   "p": 30.25,
   "d": -23.5,
   "southAtNoon": true,
   "angle": 6.6226627411549766,
   "halfMinutes": 26.490650964619906,
   "span": 52.98130192923981
  },
  {
   "p": 30.25,
   "d": 0,
   "southAtNoon": true,
   "angle": 3.794476700653062,
   "halfMinutes": 15.177906802612249,
   "span": 30.355813605224498
  },
  {
   "p": 30.25,
   "d": 23.5,
   "southAtNoon": true,
   "angle": 0.9662906601511475,
   "halfMinutes": 3.86516264060459,
   "span": 7.73032528120918
  },
  {
   "p": 34.8,
   "d": -23.5,
   "southAtNoon": true,
   "angle": 6.983552611530752,
   "halfMinutes": 27.934210446123007,
   "span": 55.868420892246014
  },
  {
   "p": 34.8,
   "d": 0,
   "southAtNoon": true,
   "angle": 4.296894289325201,
   "halfMinutes": 17.187577157300804,
   "span": 34.37515431460161
  },
  {
   "p": 34.8,
   "d": 23.5,
   "southAtNoon": true,
   "angle": 1.6102359671196516,
   "halfMinutes": 6.440943868478606,
   "span": 12.881887736957212
  },
  {
   "p": 39.916666666666664,
   "d": -23.5,
   "southAtNoon": true,
   "angle": 7.336201991442734,
   "halfMinutes": 29.344807965770936,
   "span": 58.68961593154187
  },
  {
   "p": 39.916666666666664,
   "d": 0,
   "southAtNoon": true,
   "angle": 4.828757627166956,
   "halfMinutes": 19.315030508667824,
   "span": 38.63006101733565
  },
  {
   "p": 39.916666666666664,
   "d": 23.5,
   "southAtNoon": true,
   "angle": 2.3213132628911772,
   "halfMinutes": 9.285253051564709,
   "span": 18.570506103129418
  },
  {
   "p": 55,
   "d": -23.5,
   "southAtNoon": true,
   "angle": 8.02591433900156,
   "halfMinutes": 32.10365735600624,
   "span": 64.20731471201248
  },
  {
   "p": 55,
   "d": 0,
   "southAtNoon": true,
   "angle": 6.155183934304887,
   "halfMinutes": 24.620735737219547,
   "span": 49.241471474439095
  },
  {
   "p": 55,
   "d": 23.5,
   "southAtNoon": true,
   "angle": 4.284453529608216,
   "halfMinutes": 17.137814118432864,
   "span": 34.27562823686573
  },
  {
   "p": 89.999,
   "d": -23.5,
   "southAtNoon": true,
   "angle": 7.500056753274318,
   "halfMinutes": 30.000227013097273,
   "span": 60.00045402619455
  },
  {
   "p": 89.999,
   "d": 0,
   "southAtNoon": true,
   "angle": 7.499999998870687,
   "halfMinutes": 29.99999999548275,
   "span": 59.9999999909655
  },
  {
   "p": 89.999,
   "d": 23.5,
   "southAtNoon": true,
   "angle": 7.499943244467057,
   "halfMinutes": 29.99977297786823,
   "span": 59.99954595573646
  }
 ],
 "grid": [
  {
   "q": "春分",
   "visibleSamples": 721,
   "match": 331,
   "allMatch": 660,
   "visiblePct": 0.4590846047156727
  },
  {
   "q": "清明",
   "visibleSamples": 759,
   "match": 211,
   "allMatch": 642,
   "visiblePct": 0.2779973649538867
  },
  {
   "q": "谷雨",
   "visibleSamples": 799,
   "match": 122,
   "allMatch": 638,
   "visiblePct": 0.15269086357947434
  },
  {
   "q": "立夏",
   "visibleSamples": 833,
   "match": 95,
   "allMatch": 599,
   "visiblePct": 0.11404561824729892
  },
  {
   "q": "小满",
   "visibleSamples": 863,
   "match": 57,
   "allMatch": 551,
   "visiblePct": 0.0660486674391657
  },
  {
   "q": "芒种",
   "visibleSamples": 883,
   "match": 25,
   "allMatch": 499,
   "visiblePct": 0.028312570781426953
  },
  {
   "q": "夏至",
   "visibleSamples": 891,
   "match": 19,
   "allMatch": 487,
   "visiblePct": 0.02132435465768799
  },
  {
   "q": "小暑",
   "visibleSamples": 883,
   "match": 25,
   "allMatch": 499,
   "visiblePct": 0.028312570781426953
  },
  {
   "q": "大暑",
   "visibleSamples": 863,
   "match": 57,
   "allMatch": 551,
   "visiblePct": 0.0660486674391657
  },
  {
   "q": "立秋",
   "visibleSamples": 833,
   "match": 95,
   "allMatch": 599,
   "visiblePct": 0.11404561824729892
  },
  {
   "q": "处暑",
   "visibleSamples": 799,
   "match": 122,
   "allMatch": 638,
   "visiblePct": 0.15269086357947434
  },
  {
   "q": "白露",
   "visibleSamples": 759,
   "match": 211,
   "allMatch": 642,
   "visiblePct": 0.2779973649538867
  },
  {
   "q": "秋分",
   "visibleSamples": 721,
   "match": 331,
   "allMatch": 660,
   "visiblePct": 0.4590846047156727
  },
  {
   "q": "寒露",
   "visibleSamples": 681,
   "match": 431,
   "allMatch": 642,
   "visiblePct": 0.6328928046989721
  },
  {
   "q": "霜降",
   "visibleSamples": 641,
   "match": 516,
   "allMatch": 638,
   "visiblePct": 0.8049921996879875
  },
  {
   "q": "立冬",
   "visibleSamples": 607,
   "match": 504,
   "allMatch": 599,
   "visiblePct": 0.8303130148270181
  },
  {
   "q": "小雪",
   "visibleSamples": 577,
   "match": 494,
   "allMatch": 551,
   "visiblePct": 0.8561525129982669
  },
  {
   "q": "大雪",
   "visibleSamples": 557,
   "match": 474,
   "allMatch": 499,
   "visiblePct": 0.8509874326750448
  },
  {
   "q": "冬至",
   "visibleSamples": 549,
   "match": 468,
   "allMatch": 487,
   "visiblePct": 0.8524590163934426
  },
  {
   "q": "小寒",
   "visibleSamples": 557,
   "match": 474,
   "allMatch": 499,
   "visiblePct": 0.8509874326750448
  },
  {
   "q": "大寒",
   "visibleSamples": 577,
   "match": 494,
   "allMatch": 551,
   "visiblePct": 0.8561525129982669
  },
  {
   "q": "立春",
   "visibleSamples": 607,
   "match": 504,
   "allMatch": 599,
   "visiblePct": 0.8303130148270181
  },
  {
   "q": "雨水",
   "visibleSamples": 641,
   "match": 516,
   "allMatch": 638,
   "visiblePct": 0.8049921996879875
  },
  {
   "q": "惊蛰",
   "visibleSamples": 681,
   "match": 431,
   "allMatch": 642,
   "visiblePct": 0.6328928046989721
  }
 ],
 "visible": {
  "n": 17282,
  "match": 7007,
  "allMatch": 14010
 }
}
```
## 状态增量
已核卷34原算例电子文字及卷12三表；完整到方时刻表原影未获。前轮夏至四大吉时全阳的原因、三处异文、真实宋代星出隐昼夜门控尚未恢复。以卷12−18度作清代朦影标准直接证据，不据此推宋代或六壬。E4不升格/E5 OPEN；根状态/research-log此前读空，未覆盖；增量合并本件；独立CLI/CI/P1–P8 NOT_RUN；1059前D→H、1183冬至、B/C、1256过次及旧缺口保留；main/master冻结。