# GZ477 黄道上升点逆变换与命身宫反射
2026-12-02；前驱 34c9f69e77c7568179557ca80c1db3f1785f579b。
## 接续及去重
远端HEAD已核。GitHub search_commits 上升点返回默认分支 db646673828497df85c5e6adad677ee8c3ed542a（探原命宫、中气明文与2025北京4380格节/中气版对比）及210bf37f93c7c0be8cd92bca4c9132202e6ed50f（xingtu_zhankai.py）等，提交信息实际读取，但未重新执行这些历史程序、未完整去重本研究分支。故不冒称首次发现命身反射或日出上升点、不重做节中气优劣裁判；新增受控日出锚/匀速分离、逆上升时长及文本起点异读检验。
## 本轮实际检索
《三命通会》卷2论坐命官 https://skqs.dazhishi.com/show_mqdgjrbeyz.html L7（turn243470view0）明确正月子位，三月戌时命卯；辰枢电子文本 https://www.chenshupaipan.com/books/2/335.html L8（turn243470view1）月序正月亥、二月戌，与该段后文正月子、三月戌生戌时命卯冲突，未核古刻，不称亥位独立传本确证。两候选以零基m=0正月,h=0子, B0=3-m-h,B1=2-m-h mod12；原例B0=卯、B1=寅。B1仅待核候选，不把天文拟合胜出当校勘。《紫微斗数全书》卷2安身命例 https://zh.wikisource.org/zh-hans/紫微斗数全书/全览 L1086（turn243470view2）寅起正月顺至月，逆时命顺时身；闰正月按二月。Ziwei M=2+m-h,S=2+m+h mod12。太阳月将J=11-m（GZ472的十二次/宫边界候选），卯位查询T^-1(3)或按天盘太阳J加地盘生时后读地盘卯位上的天盘支：J+3-h=B1。注意GZ472 T(s)=h+2(s-J)为24环，逆向读取应先取地盘卯的24环位置6，不能将3误作24环索引。两种命宫与紫微身宫恒等反射和分别为5/4 mod12，144/144；共同m才成立，不混农历月、节月、中气或闰月。引用均来自本轮实际可见网页返回；未重新核验此前数轮引文或PDF影像。现代上升点公式由地平向量内积推导，不依赖PDF（搜索到Swiss Ephemeris公式摘要，但未打开分析PDF、不称截图或原书核验）。
## 数学实验
冻结GZ476 ε=23.5°。太阳黄经L、赤经α=atan2(sinL cosε,cosL)、赤纬δ=asin(sinε sinL)。几何日出时角H0=-acos(-tanφ tanδ)。地方真太阳时t，以H=15(t-12)，θ=α+H；ASC=atan2(cosθ,-sinθ cosε-tanφ sinε) mod360，取东方地平交点。实际核验20736格地平向量内积≈0、东方分量全正。日出θ=α+H0时ASC=L；匀速日出锚U=L+H-H0、固定6点锚C=L+H+90，分开比较角误差。逆升时函数 θrise(L)=α(L)-acos(-tanφ tanδ(L))；相邻30°边界差×4分钟，12宫总1440恒星时分钟；在冻结太阳位置的模型中同样作为时角分钟，非真实某日1440民用分钟精确升宫。纬度[0,20,30.25,34.8,39°55′,55]，黄经24个扇区中点7.5+15k（避边界），每10分钟144样本，6×24×144=20736；同一日内太阳位置冻结，不用真实日历日期/均时差/岁差/闰月。十二宫白羊戌、金牛酉…按pal(L)=10-floor(L/30) mod12；m=floor((L-330)/30) mod12为中气月将键候选、不是紫微真实农历月或子平节月。生时以中心等时h=floor((t+1)/2) mod12。B0与B1角度分箱对比及12种常数偏置只检验这个固定输入键与宫位坐标，不代替真实节月中气版对比；统一偏置不会消除非匀速。日出校准可能使全天误差反而增大，因错误互相抵消，不把锚点精确性等同全日最佳拟合。
## 实际执行JS（本次重新运行）
```js
function run(){
const m=(x,n)=>(x%n+n)%n,wrap=x=>m(x+180,360)-180,r=Math.PI/180,e=23.5*r,at=(y,x)=>Math.atan2(y,x)/r;
const alpha=L=>m(at(Math.sin(L*r)*Math.cos(e),Math.cos(L*r)),360),dec=L=>Math.asin(Math.sin(e)*Math.sin(L*r)),rise=(L,p)=>alpha(L)-Math.acos(-Math.tan(p*r)*Math.tan(dec(L)))/r;
const asc=(theta,p)=>m(at(Math.cos(theta*r),-Math.sin(theta*r)*Math.cos(e)-Math.tan(p*r)*Math.sin(e)),360);
const pal=L=>m(10-Math.floor(m(L,360)/30),12),lat=[0,20,30.25,34.8,39+55/60,55];
let algebra={mirror5:0,mirror4:0,moonGeneral:0,example:[3,2].map(c=>m(c-2-10,12))};
for(let i=0;i<12;i++)for(let h=0;h<12;h++){let A=m(3-i-h,12),B=m(2-i-h,12),S=m(2+i+h,12);algebra.mirror5+=+(m(A+S,12)===5);algebra.mirror4+=+(m(B+S,12)===4);algebra.moonGeneral+=+(B===m(11-i+3-h,12))}
let summaries=[],examples=[],duration=[],maxAlt=0,minEast=1,anchorMax=0;
for(let p of lat){
 let spans=Array.from({length:12},(_,k)=>m(rise((k+1)*30,p)-rise(k*30,p),360)*4);
 duration.push({p,minutes:spans,min:Math.min(...spans),max:Math.max(...spans),sum:spans.reduce((a,b)=>a+b,0),ratio:Math.max(...spans)/Math.min(...spans)});
 let arr=[];
 for(let k=0;k<24;k++){let L=k*15+7.5,ar=alpha(L),H0=rise(L,p)-ar,month=m(Math.floor((L-330)/30),12),J=m(11-month,12);
 anchorMax=Math.max(anchorMax,Math.abs(wrap(asc(ar+H0,p)-L)));
 for(let i=0;i<144;i++){let t=i/6,H=(t-12)*15,theta=ar+H,A=asc(theta,p),h=m(Math.floor((t+1)/2),12),B0=m(3-month-h,12),B1=m(2-month-h,12),S=m(2+month+h,12),uni=m(L+H-H0,360),clock=m(L+H+90,360),truePal=pal(A);
 let a=A*r,th=theta*r,pp=p*r;let east=-Math.sin(th)*Math.cos(a)+Math.cos(th)*Math.sin(a)*Math.cos(e),alt=Math.cos(pp)*(Math.cos(th)*Math.cos(a)+Math.sin(th)*Math.sin(a)*Math.cos(e))+Math.sin(pp)*Math.sin(a)*Math.sin(e);maxAlt=Math.max(maxAlt,Math.abs(alt));minEast=Math.min(minEast,east);
 arr.push({truePal,B0,B1,uniform:pal(uni),clock:pal(clock),err:wrap(uni-A),clockErr:wrap(clock-A),corrected:m(J+3-h,12),S,month,h});
 }
 }
 let score=(k,off=0)=>arr.filter(x=>m(x[k]+off,12)===x.truePal).length,stats=k=>({mae:arr.reduce((s,x)=>s+Math.abs(x[k]),0)/arr.length,max:Math.max(...arr.map(x=>Math.abs(x[k])))});
 summaries.push({p,n:arr.length,B0:score("B0"),B1:score("B1"),uniform:score("uniform"),clock:score("clock"),sunriseError:stats("err"),clockError:stats("clockErr"),offsets:Array.from({length:12},(_,i)=>score("B1",i))});
 for(let L of [0,90,180,270]){let ar=alpha(L),H0=rise(L,p)-ar;examples.push({p,L,sunrise:12+H0/15,ascAt6:asc(ar-90,p),sixError:wrap(asc(ar-90,p)-L),after2h:asc(ar+H0+30,p),increment2h:m(asc(ar+H0+30,p)-L,360)})}
}
const combined=Array.from({length:12},(_,i)=>summaries.reduce((s,x)=>s+x.offsets[i],0));
return {algebra,duration,summaries,examples,validation:{maxAltitudeSine:maxAlt,minEast,anchorMax},combined,n:summaries.reduce((s,x)=>s+x.n,0)};
}
console.log(JSON.stringify(run(),null,2));
```
## 实际输出
```json
{
  "algebra": {
    "mirror5": 144,
    "mirror4": 144,
    "moonGeneral": 144,
    "example": [
      3,
      2
    ]
  },
  "duration": [
    {
      "p": 0,
      "minutes": [
        111.5985922603636,
        119.62883890172839,
        128.772568837908,
        128.772568837908,
        119.62883890172839,
        111.5985922603636,
        111.5985922603636,
        119.62883890172816,
        128.77256883790824,
        128.772568837908,
        119.62883890172816,
        111.59859226036383
      ],
      "min": 111.5985922603636,
      "max": 128.77256883790824,
      "sum": 1440,
      "ratio": 1.153890620210308
    },
    {
      "p": 20,
      "minutes": [
        94.61131392335415,
        105.82967175473323,
        123.13564244003601,
        134.40949523578,
        133.42800604872355,
        128.58587059737306,
        128.58587059737306,
        133.42800604872332,
        134.40949523578047,
        123.13564244003601,
        105.829671754733,
        94.61131392335437
      ],
      "min": 94.61131392335415,
      "max": 134.40949523578047,
      "sum": 1440.0000000000002,
      "ratio": 1.4206492824385395
    },
    {
      "p": 30.25,
      "minutes": [
        84.34089054947299,
        97.3207187414232,
        119.5817167572859,
        137.96342091853012,
        141.93695906203357,
        138.85629397125422,
        138.85629397125422,
        141.93695906203357,
        137.96342091853035,
        119.5817167572859,
        97.32071874142275,
        84.34089054947344
      ],
      "min": 84.34089054947299,
      "max": 141.93695906203357,
      "sum": 1440.0000000000002,
      "ratio": 1.6828961389585477
    },
    {
      "p": 34.8,
      "minutes": [
        79.08129656247434,
        92.87615951377802,
        117.68279634225587,
        139.86234133356015,
        146.38151828967875,
        144.11588795825287,
        144.1158879582531,
        146.3815182896783,
        139.86234133356038,
        117.68279634225587,
        92.87615951377802,
        79.08129656247456
      ],
      "min": 79.08129656247434,
      "max": 146.38151828967875,
      "sum": 1440.0000000000002,
      "ratio": 1.8510257754061625
    },
    {
      "p": 39.916666666666664,
      "minutes": [
        72.39638812582848,
        87.11299506632417,
        115.16187688245532,
        142.3832607933607,
        152.1446827371326,
        150.80079639489873,
        150.80079639489873,
        152.14468273713237,
        142.38326079336093,
        115.16187688245532,
        87.11299506632395,
        72.39638812582871
      ],
      "min": 72.39638812582848,
      "max": 152.1446827371326,
      "sum": 1440,
      "ratio": 2.1015507358281145
    },
    {
      "p": 55,
      "minutes": [
        44.0302524753281,
        60.38803079688864,
        102.03182301144875,
        155.51331466436727,
        178.86964700656813,
        179.16693204539888,
        179.1669320453991,
        178.86964700656767,
        155.5133146643675,
        102.03182301144852,
        60.38803079688864,
        44.030252475328325
      ],
      "min": 44.0302524753281,
      "max": 179.1669320453991,
      "sum": 1439.9999999999995,
      "ratio": 4.0691779395494825
    }
  ],
  "summaries": [
    {
      "p": 0,
      "n": 3456,
      "B0": 504,
      "B1": 2592,
      "uniform": 3216,
      "clock": 3216,
      "sunriseError": {
        "mae": 2.009305099513763,
        "max": 4.897657610999431
      },
      "clockError": {
        "mae": 2.009305099513763,
        "max": 4.897657610999431
      },
      "offsets": [
        2592,
        504,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        360
      ]
    },
    {
      "p": 20,
      "n": 3456,
      "B0": 548,
      "B1": 2504,
      "uniform": 2588,
      "clock": 2804,
      "sunriseError": {
        "mae": 7.529661156051945,
        "max": 20.20783296429795
      },
      "clockError": {
        "mae": 5.784476456900644,
        "max": 12.526221557084
      },
      "offsets": [
        2504,
        548,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        404
      ]
    },
    {
      "p": 30.25,
      "n": 3456,
      "B0": 684,
      "B1": 2232,
      "uniform": 2092,
      "clock": 2416,
      "sunriseError": {
        "mae": 11.842347404318875,
        "max": 30.579595778361636
      },
      "clockError": {
        "mae": 9.127896010094156,
        "max": 17.795057788803092
      },
      "offsets": [
        2232,
        684,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        540
      ]
    },
    {
      "p": 34.8,
      "n": 3456,
      "B0": 776,
      "B1": 2048,
      "uniform": 1858,
      "clock": 2200,
      "sunriseError": {
        "mae": 14.094313374032785,
        "max": 36.24302931681757
      },
      "clockError": {
        "mae": 10.879544232773116,
        "max": 20.590691756483693
      },
      "offsets": [
        2048,
        776,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        632
      ]
    },
    {
      "p": 39.916666666666664,
      "n": 3456,
      "B0": 886,
      "B1": 1816,
      "uniform": 1646,
      "clock": 1944,
      "sunriseError": {
        "mae": 16.99671641994411,
        "max": 43.58881189805493
      },
      "clockError": {
        "mae": 13.132231726135617,
        "max": 24.234831110937876
      },
      "offsets": [
        1816,
        886,
        4,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        750
      ]
    },
    {
      "p": 55,
      "n": 3456,
      "B0": 1052,
      "B1": 1060,
      "uniform": 1044,
      "clock": 1084,
      "sunriseError": {
        "mae": 29.992560986861164,
        "max": 77.23094159950142
      },
      "clockError": {
        "mae": 23.10222239148089,
        "max": 41.04497002987591
      },
      "offsets": [
        1060,
        1052,
        196,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        152,
        996
      ]
    }
  ],
  "examples": [
    {
      "p": 0,
      "L": 0,
      "sunrise": 6,
      "ascAt6": 0,
      "sixError": 0,
      "after2h": 32.193142209477,
      "increment2h": 32.193142209477
    },
    {
      "p": 0,
      "L": 90,
      "sunrise": 6,
      "ascAt6": 90,
      "sixError": 0,
      "after2h": 117.8996480650909,
      "increment2h": 27.8996480650909
    },
    {
      "p": 0,
      "L": 180,
      "sunrise": 6,
      "ascAt6": 180,
      "sixError": 0,
      "after2h": 212.193142209477,
      "increment2h": 32.193142209477
    },
    {
      "p": 0,
      "L": 270,
      "sunrise": 6,
      "ascAt6": 270,
      "sixError": 0,
      "after2h": 297.8996480650909,
      "increment2h": 27.8996480650909
    },
    {
      "p": 20,
      "L": 0,
      "sunrise": 6,
      "ascAt6": 0,
      "sixError": 0,
      "after2h": 37.608478294355734,
      "increment2h": 37.608478294355734
    },
    {
      "p": 20,
      "L": 90,
      "sunrise": 5.3929438019687215,
      "ascAt6": 98.25783883817871,
      "sixError": 8.257838838178714,
      "after2h": 116.8135127996693,
      "increment2h": 26.813512799669297
    },
    {
      "p": 20,
      "L": 180,
      "sunrise": 6,
      "ascAt6": 180,
      "sixError": 0,
      "after2h": 208.02611522905323,
      "increment2h": 28.026115229053232
    },
    {
      "p": 20,
      "L": 270,
      "sunrise": 6.6070561980312785,
      "ascAt6": 261.7421611618213,
      "sixError": -8.257838838178714,
      "after2h": 299.1789339173991,
      "increment2h": 29.178933917399092
    },
    {
      "p": 30.25,
      "L": 0,
      "sunrise": 6,
      "ascAt6": 0,
      "sixError": 0,
      "after2h": 41.676377896803444,
      "increment2h": 41.676377896803444
    },
    {
      "p": 30.25,
      "L": 90,
      "sunrise": 5.020722100803036,
      "ascAt6": 103.09110187629307,
      "sixError": 13.091101876293123,
      "after2h": 116.20486377082375,
      "increment2h": 26.20486377082375
    },
    {
      "p": 30.25,
      "L": 180,
      "sunrise": 6,
      "ascAt6": 180,
      "sixError": 0,
      "after2h": 205.96505277798218,
      "increment2h": 25.96505277798218
    },
    {
      "p": 30.25,
      "L": 270,
      "sunrise": 6.979277899196965,
      "ascAt6": 256.90889812370693,
      "sixError": -13.091101876293123,
      "after2h": 300.1166013419731,
      "increment2h": 30.11660134197308
    },
    {
      "p": 34.8,
      "L": 0,
      "sunrise": 6,
      "ascAt6": 0,
      "sixError": 0,
      "after2h": 44.039047735319514,
      "increment2h": 44.039047735319514
    },
    {
      "p": 34.8,
      "L": 90,
      "sunrise": 4.827337540308471,
      "ascAt6": 105.49006520076858,
      "sixError": 15.49006520076864,
      "after2h": 115.89962342759088,
      "increment2h": 25.899623427590882
    },
    {
      "p": 34.8,
      "L": 180,
      "sunrise": 6,
      "ascAt6": 180,
      "sixError": 0,
      "after2h": 205.01880819750076,
      "increment2h": 25.01880819750079
    },
    {
      "p": 34.8,
      "L": 270,
      "sunrise": 7.172662459691529,
      "ascAt6": 254.50993479923142,
      "sixError": -15.49006520076864,
      "after2h": 300.6694020256275,
      "increment2h": 30.669402025627505
    },
    {
      "p": 39.916666666666664,
      "L": 0,
      "sunrise": 6,
      "ascAt6": 0,
      "sixError": 0,
      "after2h": 47.34908738309787,
      "increment2h": 47.34908738309787
    },
    {
      "p": 39.916666666666664,
      "L": 90,
      "sunrise": 4.5778543345767995,
      "ascAt6": 108.44885868083884,
      "sixError": 18.44885868083884,
      "after2h": 115.51327902449475,
      "increment2h": 25.51327902449475
    },
    {
      "p": 39.916666666666664,
      "L": 180,
      "sunrise": 6,
      "ascAt6": 180,
      "sixError": 0,
      "after2h": 203.9096660159685,
      "increment2h": 23.90966601596847
    },
    {
      "p": 39.916666666666664,
      "L": 270,
      "sunrise": 7.4221456654232005,
      "ascAt6": 251.55114131916116,
      "sixError": -18.44885868083884,
      "after2h": 301.46932034521376,
      "increment2h": 31.46932034521376
    },
    {
      "p": 55,
      "L": 0,
      "sunrise": 6,
      "ascAt6": 0,
      "sixError": 0,
      "after2h": 65.79850100967377,
      "increment2h": 65.79850100967377
    },
    {
      "p": 55,
      "L": 90,
      "sunrise": 3.4408351047277606,
      "ascAt6": 119.6603312067349,
      "sixError": 29.660331206734895,
      "after2h": 113.76939763284571,
      "increment2h": 23.76939763284571
    },
    {
      "p": 55,
      "L": 180,
      "sunrise": 5.999999999999999,
      "ascAt6": 180,
      "sixError": 0,
      "after2h": 200.13584651843288,
      "increment2h": 20.135846518432913
    },
    {
      "p": 55,
      "L": 270,
      "sunrise": 8.55916489527224,
      "ascAt6": 240.33966879326508,
      "sixError": -29.660331206734895,
      "after2h": 307.54760220353194,
      "increment2h": 37.54760220353194
    }
  ],
  "validation": {
    "maxAltitudeSine": 1.5959455978986625e-15,
    "minEast": 0.7188191636476353,
    "anchorMax": 0
  },
  "combined": [
    12252,
    4450,
    200,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    152,
    3682
  ],
  "n": 20736
}
```
## 状态增量
古刻原影、考成上编原术、GZ476到方表及6.72′残差、宋代星隐星出、GZ475夏至表及三处残差、1059前独立D→H、1183冬至B/C、1256过次及旧缺口均未闭。本次不升格E4/E5 OPEN；CLI/CI/P1–P8 NOT_RUN（实际V8公式执行不等独立CLI）；根状态/research-log此前读空未覆盖，状态日志增量合并本件；main/master冻结。