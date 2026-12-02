# GZ479 周年/周日双轴与星学大成日出校正
2026-12-02；前驱 46c6a7926c792444e39d78d03a0dd074a02810be。
## 用户补充纳入主线
用户提出中国计时等分、月建、公转，时辰、自转，月将为地球视太阳运动。现代解释需分层：平气为回归年等时间，定气为太阳视黄经15°等角，月建为节月/斗建编码，月将为日躔辰次或宫位编码（实际历史边界另核），时辰为太阳日周周期的等时分箱，不是公转分箱；朔望月另属日月相对运动。太阳日含公转影响，回归年近似365.2422平均太阳日，按理想匀速关系每年366.2422恒星日，恒星日86164.090539秒，与平均太阳日差235.909461秒；以回归年近似，严格惯性/恒星年及地轴进动略异，非高精度定义。地球日心黄经与地心几何太阳黄经相差180°（同参考平面、同历元、忽略视位置改正），方向并不因此反转；支序反向来自编码/坐标选择，不称古人已经采用日心说。
## 实际网页证据（本轮工具返回）
- 《历象考成》上编卷1 https://zh.wikisource.org/zh-hans/御制历象考成_(四库全书本)/上编卷01 (turn239682search0)，CTP https://ctext.org/wiki.pl?chapter=562819&if=gb&remap=gb 条17 (turn239682search1)：赤道360度、十二宫时各30度，黄道节气15度，地平24向15度；黄赤互变、因地平求黄赤。仅电子文本，不核古刻。
- 《历象考成》上编卷4 https://ctext.org/wiki.pl?chapter=845853&if=gb&remap=gb 条77 (turn239682search5)：平时/用时分别含太阳平行实行差与黄赤升度差，原文45度时升度差2度29分。此处同升差不是纬度cara，不混。下编卷2 https://ctext.org/wiki.pl?chapter=95726&if=gb&remap=gb 条138 (turn239682search3) 的正升/斜升/横升指月生明方向/黄道斜倚，不视为印度升宫时长表。
- 《协纪辨方书》卷1 https://www.zhonghuashu.com/wiki/钦定协纪辨方书_(四库全书本)/卷01 (turn380749search2)：初昏斗杓、夜半斗衡、平旦斗魁，列月将及建将反向；斗建是观测传统与历法编码，非地球公转角本身的古定义。卷12月建节气月将中气引文在本轮仅见现代释读 https://xuebz.com/baike/guoxue/xiejibianfangshu/12-juan12 (turn380749search1)，不冒称本轮核原刻。
- 明万民英《星学大成》卷6安命论，https://zh.wikisource.org/zh-hans/星学大成_(四库全书本)/卷06 L114–126 (turn380749view0)，CTP https://ctext.org/wiki.pl?chapter=363035&if=gb&remap=gb 条5 (turn781895search0)：明确批评日出固定卯，冬夏日出辰/寅则改相应时位，并论太阳过宫度数。原文小寒至芒种、小暑至大雪俱出卯；冬至后十九日出辰初初刻、夏至后十五日出寅正四刻。历史刻制、所用地点及其“极长极短”日期原因未核，不能直接把这些日期作真实夏至冬至日出或用现代分箱校改。L119–126另明天轮转地轮定；身宫论主张月数至酉，而非只取月所在宫，与紫微月序身宫不是已证同式，待续。此为明代传世文本中日出锚离散校正的实际明文，不证明早期子平由精确升宫压缩而来。
- 果老星宗相关搜索仅二手 https://taibu.app/guicang/guolao_xingzong/ (turn781895search2)、https://www.scribd.com/document/898161904/ (turn781895search3) 载太阳宫加生时及冬夏寅辰改锚，未取得古刻/完整版本，作线索，不当独立古证。
## 实验设计和结果分账
现代热带黄经模型，子0...亥11，白羊戌，B=2+floor(mod(L−315,360)/30),J=10−floor(L/30) mod12。24个15°扇区中点，B+J=1/2各12组（六合常量仅中气至下节，节至中气偏一位）。此为等黄经各半，非全年各半天数，历史太阳入次边界及岁差另算。太阳日周以地方真太阳时t和H=15(t−12)，地方恒星时theta=alpha(L)+H；Asc几何东方交点同GZ477，月将J加生时h读卯 J+3−h。按《星学大成》日出在寅卯辰改锚，构造J+k−h，k=几何日出所属等时支；另比较以日出为零点重新分箱、建代将、连续6点/连续日出锚。六纬度、24黄经中点、144十分钟=20736，冻结ε23.5°，同GZ477；144个日出锚精确重合为几何恒等。原书不是本实验所有参数来源，现代地平几何、纬度及分箱为明确实验选择。季节改锚在本采样中并未改善全日匹配，不否定原书实际历史使用，亦不按最佳匹配判传承。建代将8838与默认分支节/中气实验不同坐标/起点/输入，不以此翻案。
## 实际执行代码
```js
function run(){
const r=Math.PI/180,mod=(x,n)=>(x%n+n)%n,wrap=x=>mod(x+180,360)-180,at=(y,x)=>Math.atan2(y,x)/r,e=23.5*r,B="子丑寅卯辰巳午未申酉戌亥";
const alpha=L=>mod(at(Math.sin(L*r)*Math.cos(e),Math.cos(L*r)),360),dec=L=>Math.asin(Math.sin(e)*Math.sin(L*r)),asc=(th,p)=>mod(at(Math.cos(th*r),-Math.sin(th*r)*Math.cos(e)-Math.tan(p*r)*Math.sin(e)),360),pal=L=>mod(10-Math.floor(mod(L,360)/30),12),hour=t=>mod(Math.floor((t+1)/2),12);
const annual=Array.from({length:24},(_,i)=>{let L=7.5+15*i,build=mod(2+Math.floor(mod(L-315,360)/30),12),general=pal(L);return {L,build:B[build],general:B[general],sum:mod(build+general,12),ideal:mod(1-build,12)===general}});
const out=[];let zero=0,all=0;
for(let p of [0,20,30.25,34.8,39+55/60,55]){
let n=0, scores={fixed:0,seasonal:0,shiftedHour:0,monthBuild:0,continuousFixed:0,continuousSunrise:0},fixedErr=0,correctedErr=0,rs={};
for(let i=0;i<24;i++){let L=7.5+15*i,ar=alpha(L),H0=-Math.acos(-Math.tan(p*r)*Math.tan(dec(L)))/r,t0=12+H0/15,j=pal(L),k=hour(t0),b=mod(2+Math.floor(mod(L-315,360)/30),12);
rs[B[k]]=(rs[B[k]]??0)+1; zero+=+(Math.abs(wrap(asc(ar+H0,p)-L))<1e-9);
for(let s=0;s<144;s++){let t=s/6,H=(t-12)*15,h=hour(t),A=asc(ar+H,p),truePal=pal(A),fixed=mod(j+3-h,12),seasonal=mod(j+k-h,12),shifted=mod(j-Math.floor((t-t0+1)/2),12),mb=mod(1-b+3-h,12),u0=mod(L+H+90,360),u1=mod(L+H-H0,360);for(let [name,val] of Object.entries({fixed,seasonal,shiftedHour:shifted,monthBuild:mb,continuousFixed:pal(u0),continuousSunrise:pal(u1)}))scores[name]+=+(val===truePal);fixedErr+=Math.abs(wrap(u0-A));correctedErr+=Math.abs(wrap(u1-A));n++}
}out.push({p,n,rs,scores,fixedMAE:fixedErr/n,correctedMAE:correctedErr/n});all+=n}
let totals={};for(let name of Object.keys(out[0].scores))totals[name]=out.reduce((s,x)=>s+x.scores[name],0);
const Y=365.2422,sidereal=86400*Y/(Y+1);
return {annual,annualCounts:{sum1:annual.filter(x=>x.sum===1).length,sum2:annual.filter(x=>x.sum===2).length},out,totals,all,zero,year:{Y,sidereal,solarMinusSidereal:86400-sidereal,annualMeanMotion:360/Y,siderealRotations:Y+1}};
}
console.log(JSON.stringify(run(),null,2));
```
## 实际输出
```json
{
  "annual": [
    {
      "L": 7.5,
      "build": "卯",
      "general": "戌",
      "sum": 1,
      "ideal": true
    },
    {
      "L": 22.5,
      "build": "辰",
      "general": "戌",
      "sum": 2,
      "ideal": false
    },
    {
      "L": 37.5,
      "build": "辰",
      "general": "酉",
      "sum": 1,
      "ideal": true
    },
    {
      "L": 52.5,
      "build": "巳",
      "general": "酉",
      "sum": 2,
      "ideal": false
    },
    {
      "L": 67.5,
      "build": "巳",
      "general": "申",
      "sum": 1,
      "ideal": true
    },
    {
      "L": 82.5,
      "build": "午",
      "general": "申",
      "sum": 2,
      "ideal": false
    },
    {
      "L": 97.5,
      "build": "午",
      "general": "未",
      "sum": 1,
      "ideal": true
    },
    {
      "L": 112.5,
      "build": "未",
      "general": "未",
      "sum": 2,
      "ideal": false
    },
    {
      "L": 127.5,
      "build": "未",
      "general": "午",
      "sum": 1,
      "ideal": true
    },
    {
      "L": 142.5,
      "build": "申",
      "general": "午",
      "sum": 2,
      "ideal": false
    },
    {
      "L": 157.5,
      "build": "申",
      "general": "巳",
      "sum": 1,
      "ideal": true
    },
    {
      "L": 172.5,
      "build": "酉",
      "general": "巳",
      "sum": 2,
      "ideal": false
    },
    {
      "L": 187.5,
      "build": "酉",
      "general": "辰",
      "sum": 1,
      "ideal": true
    },
    {
      "L": 202.5,
      "build": "戌",
      "general": "辰",
      "sum": 2,
      "ideal": false
    },
    {
      "L": 217.5,
      "build": "戌",
      "general": "卯",
      "sum": 1,
      "ideal": true
    },
    {
      "L": 232.5,
      "build": "亥",
      "general": "卯",
      "sum": 2,
      "ideal": false
    },
    {
      "L": 247.5,
      "build": "亥",
      "general": "寅",
      "sum": 1,
      "ideal": true
    },
    {
      "L": 262.5,
      "build": "子",
      "general": "寅",
      "sum": 2,
      "ideal": false
    },
    {
      "L": 277.5,
      "build": "子",
      "general": "丑",
      "sum": 1,
      "ideal": true
    },
    {
      "L": 292.5,
      "build": "丑",
      "general": "丑",
      "sum": 2,
      "ideal": false
    },
    {
      "L": 307.5,
      "build": "丑",
      "general": "子",
      "sum": 1,
      "ideal": true
    },
    {
      "L": 322.5,
      "build": "寅",
      "general": "子",
      "sum": 2,
      "ideal": false
    },
    {
      "L": 337.5,
      "build": "寅",
      "general": "亥",
      "sum": 1,
      "ideal": true
    },
    {
      "L": 352.5,
      "build": "卯",
      "general": "亥",
      "sum": 2,
      "ideal": false
    }
  ],
  "annualCounts": {
    "sum1": 12,
    "sum2": 12
  },
  "out": [
    {
      "p": 0,
      "n": 3456,
      "rs": {
        "卯": 24
      },
      "scores": {
        "fixed": 2592,
        "seasonal": 2592,
        "shiftedHour": 2592,
        "monthBuild": 1584,
        "continuousFixed": 3216,
        "continuousSunrise": 3216
      },
      "fixedMAE": 2.009305099513763,
      "correctedMAE": 2.009305099513763
    },
    {
      "p": 20,
      "n": 3456,
      "rs": {
        "卯": 24
      },
      "scores": {
        "fixed": 2504,
        "seasonal": 2504,
        "shiftedHour": 2340,
        "monthBuild": 1600,
        "continuousFixed": 2804,
        "continuousSunrise": 2588
      },
      "fixedMAE": 5.784476456900644,
      "correctedMAE": 7.529661156051942
    },
    {
      "p": 30.25,
      "n": 3456,
      "rs": {
        "卯": 24
      },
      "scores": {
        "fixed": 2232,
        "seasonal": 2232,
        "shiftedHour": 1940,
        "monthBuild": 1560,
        "continuousFixed": 2416,
        "continuousSunrise": 2092
      },
      "fixedMAE": 9.127896010094156,
      "correctedMAE": 11.842347404318875
    },
    {
      "p": 34.8,
      "n": 3456,
      "rs": {
        "卯": 16,
        "寅": 4,
        "辰": 4
      },
      "scores": {
        "fixed": 2048,
        "seasonal": 1604,
        "shiftedHour": 1762,
        "monthBuild": 1524,
        "continuousFixed": 2200,
        "continuousSunrise": 1858
      },
      "fixedMAE": 10.879544232773116,
      "correctedMAE": 14.094313374032785
    },
    {
      "p": 39.916666666666664,
      "n": 3456,
      "rs": {
        "卯": 12,
        "寅": 6,
        "辰": 6
      },
      "scores": {
        "fixed": 1816,
        "seasonal": 1314,
        "shiftedHour": 1558,
        "monthBuild": 1474,
        "continuousFixed": 1944,
        "continuousSunrise": 1646
      },
      "fixedMAE": 13.132231726135617,
      "correctedMAE": 16.996716419944107
    },
    {
      "p": 55,
      "n": 3456,
      "rs": {
        "卯": 8,
        "寅": 8,
        "辰": 8
      },
      "scores": {
        "fixed": 1060,
        "seasonal": 1020,
        "shiftedHour": 994,
        "monthBuild": 1096,
        "continuousFixed": 1084,
        "continuousSunrise": 1044
      },
      "fixedMAE": 23.10222239148089,
      "correctedMAE": 29.992560986861164
    }
  ],
  "totals": {
    "fixed": 12252,
    "seasonal": 11266,
    "shiftedHour": 11186,
    "monthBuild": 8838,
    "continuousFixed": 13664,
    "continuousSunrise": 12444
  },
  "all": 20736,
  "zero": 144,
  "year": {
    "Y": 365.2422,
    "sidereal": 86164.09053899304,
    "solarMinusSidereal": 235.90946100695874,
    "annualMeanMotion": 0.9856473320990837,
    "siderealRotations": 366.2422
  }
}
```
## 状态
本轮取得中国文献季节离散日出修正明文，但未取得中国非均匀升时表原件；阿拉伯原文/Hypsicles原稿、GZ477子亥异读、GZ476到方表与6.72′残差、GZ475夏至及异文、真实宋星隐星出、1059年前独立D→H、1183冬至B/C、1256过次/1182残片等继续保留。此前轮网页证据未在本轮逐一回核，凡旧资料仅按仓库前驱引用，不视为本轮实查。E4不升格/E5 OPEN，CLI/CI/P1–P8 NOT_RUN，根状态/research-log此前读空未覆盖，增量合并本件，main/master冻结。