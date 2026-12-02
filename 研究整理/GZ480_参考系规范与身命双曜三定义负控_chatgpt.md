# GZ480 参考系长期门禁与身命双曜三定义负控
2026-12-02；前驱GZ479 0412c20cd820d6d0046aa285631d8eee989f7d35。
## 用户明确指示与实际落盘
用户要求所有历法结构参考点与校正拆解，写项目与记忆。正式方法规范§14已提交900ba8196c7e488481b2f9757286ef176f1f19c5，长期项目记忆凭证bf58f75045c703904d5d2d26081dd181189aefbb，README入口45d374e98ef856c745f97783782b85cf07d6c393。ChatGPT产品记忆无法直接写入或核验，不称已保存；项目仓库为持续凭证。
## evidence_status（本轮真实工具回传）
- 识典四库电子《星学大成》卷4 https://www.shidianguji.com/book/SK1609/chapter/1kg7bbkajp4wa L14（本轮turn155498view1）：星盘或问先谈天体日周、太阳东出太阴西没；后论天盘加/地盘关、地盘卯酉定地与天盘卯酉不同；末同时提出以太阳数卯、太阴数酉，以及以命对宫之度为身，反对直接指太阴为身。明确这两种表述存在待解张力，不将日月升没理解为所有月相同时发生。
- 识典卷6安命论 https://www.shidianguji.com/book/SK1609/chapter/1kg7bbr6e55ah L14（turn155498view0）重新实查日出卯/寅辰修正及太阳过宫，对度例。
- 周易天地卷6 https://www.64gua.com/index.php?c=son&id=1556&s=book L96–112（turn369325view0）太阴数至酉；L576–579 同卷后部又直接以月所在宫为身并三日前后宫。此为电子传本不同章节/编纂层可能差异，未核古刻，不强判作者自相矛盾、独立版本或年代；CTP/其他检索见本轮turn385497search0/5，未核原刻。以前各轮未经实际回读的来源/截图/引文，保持待复核，不因仓库留存就升为本轮已验证原文。
## reference_frame（按§14十五字段；候选明确）
| 字段 | 七政离散双曜 | 几何上升/下降 | 紫微对照 |
|---|---|---|---|
| physical_cycle | 太阳周年、月球运动与日月相位、周日 | 天体地平事件与自转 | 民历月序、周日 |
| observer | 地心宫位代理＋固定地盘 | 地心方向＋理想观测地平（非真实站心） | 历日/术式地点待核 |
| plane | 黄道宫位→地盘时支 | 黄道、赤道、地平 | 离散支环，非已证实际黄道 |
| zero | 白羊戌、子0，卯3、酉9 | 春分0°、东升西没 | 寅起正月；子时0 |
| epoch | 现代热带模型；古纪元UNKNOWN | ε23.5°冻结；无实际JD | 文本/历法版本UNKNOWN |
| orientation | 黄经增支号减、时支增、逆读天盘 | 黄经向东、θ增；ASC向东选根、DSC对点 | 月序加，身宫顺时 |
| timescale | 12等时支，非实际星出/日出修正 | 地方恒星时角；θ差/15为恒星时小时 | 离散时支 |
| angle_unit | 12宫号30°；不等古宿度 | 360现代度 | 宫序 |
| partition | 太阳/月亮等宫，时辰等分 | 连续，测试24个15°区间中点 | 民历月份分箱、闰月规则待核 |
| site | 无纬度输入；待核万氏历史地点 | 0/20/30.25/34.8/39°55′/55°N | 无实际位置代理 |
| boundary | 左闭右开，宫边界及时支约定 | h_alt=0，月中心，忽略折射/视差；东方/西方 | 真实历月/闰月/日界未载入 |
| corrections | 固定卯酉；方向相同假设；日出改锚另层 | 黄赤变换→赤纬→升没时角→ASC/DSC；月黄纬±5°；不含视差等 | 本轮m0=11−Js是共享候选，不是真实农历月 |
| encoding | Js/Jm/h → M,S1/S2/S3 | λ,β,φ,θ → 角度及白羊戌分箱 | Z=2+m0+h |
| output_semantics | 太阳数卯M；太阴所在宫S1；太阴数酉S2；命对宫S3 | 黄道地平交点、天体升落事件（不同量） | 身宫离散标签 |
| evidence | 卷4/6电子文本；S2方向候选，古刻待核 | 现代几何负控，不作历史实测 | 既有GZ477公式；实际农历月未输入 |
## correction_ledger
C1 固定太阳宫及出生时支、只改变月宫：12×12×12=1728，M=Js+3−h；S1=Jm、S2=Jm+9−h（同向候选）、S3=M+6；任意两者各144/1728同，S2−S3=Jm−Js模12。固定144种(Js,h)，每种S2有12输出；不能由仅太阳月序+时支确定。S2与共享太阳键的紫微身宫候选亦144/1728同，不是实际农历月验证；宫相位0表示同宫，不严格瞬时合朔；四相例取宫中心同相位，非真实出生数据。
C2 月亮黄纬消融：冻结λ、ε=23.5、φ与理想地平，β取−5/0/+5°。赤道向量由(x,y,z)旋转ε；H=acos(−tanφ tanδ)，月落θ=α+H，DSC=ASC+180。实际6×24×3=432格；β0 144格全部黄道交点吻合浮点误差≤2.28e−13°，β±5在京师最大10.0633°，各21/24同宫；55°最大25.4433°，各14/24同宫。此为几何月亮固定方向，未用站心视差/折射/月球运动，不声称真实古月落。月黄纬是物理输入，非把误差都归岁差。
C3 太阳升与月亮落事件分离：同一冻结方向、β=0，日月黄经差180°时同一地方恒星时；相差0时太阳升落间隔（取圆周短差）并非同一时刻；±90°时京师差约3.80–7.57恒星小时。注意离散S2=S3发生同宫相位，而同时日出月落发生相反黄经；这是不同输出语义，不能拿一个代替另一个。以上皆理想球面几何，不等实际月相/光照/历法记录。
## 实际执行JS
```js
function run(){
const m=(x,n)=>(x%n+n)%n,w=x=>m(x+180,360)-180,B="子丑寅卯辰巳午未申酉戌亥",R=Math.PI/180,e=23.5*R,deg=x=>x/R,atan=(y,x)=>deg(Math.atan2(y,x)),pal=x=>m(10-Math.floor(m(x,360)/30),12);
let rows=[],counts={n:0,dualOpp:0,dualLunar:0,oppLunar:0,dualZiwei:0},phase=[],distinct=[];
for(let s=0;s<12;s++)for(let l=0;l<12;l++)for(let h=0;h<12;h++){let M=m(s+3-h,12),S=m(l+9-h,12),O=m(M+6,12),L=l,m0=m(11-s,12),Z=m(2+m0+h,12);rows.push({s,l,h,M,S,O,L,Z,phase:m(s-l,12)});counts.n++;counts.dualOpp+=+(S===O);counts.dualLunar+=+(S===L);counts.oppLunar+=+(O===L);counts.dualZiwei+=+(S===Z);}
for(let k=0;k<12;k++){let a=rows.filter(x=>x.phase===k);phase.push({delta:30*k,n:a.length,dualOpp:a.filter(x=>x.S===x.O).length,bodyMinusOpp:[...new Set(a.map(x=>m(x.S-x.O,12)))]});}
for(let s=0;s<12;s++)for(let h=0;h<12;h++){let a=rows.filter(x=>x.s===s&&x.h===h);distinct.push(new Set(a.map(x=>x.S)).size)}
function eq(l,b){let x=Math.cos(b*R)*Math.cos(l*R),y=Math.cos(b*R)*Math.sin(l*R),z=Math.sin(b*R);return {a:m(atan(y*Math.cos(e)-z*Math.sin(e),x),360),d:Math.asin(y*Math.sin(e)+z*Math.cos(e))/R}}
function asc(theta,p){return m(atan(Math.cos(theta*R),-Math.sin(theta*R)*Math.cos(e)-Math.tan(p*R)*Math.sin(e)),360)}
function event(l,b,p,setting){let {a,d}=eq(l,b),v=-Math.tan(p*R)*Math.tan(d*R);if(Math.abs(v)>1)return null;let H=deg(Math.acos(v)),theta=m(a+(setting?H:-H),360),A=asc(theta,p),D=m(A+180,360);return {theta,A,D,err:w((setting?D:A)-l)}}
let geo=[],phaseGeo=[];for(let p of [0,20,30.25,34.8,39+55/60,55])for(let b of [-5,0,5]){let a=[];for(let k=0;k<24;k++){let l=7.5+15*k,x=event(l,b,p,true);if(x)a.push({l,...x})}geo.push({p,b,n:a.length,MAE:a.reduce((s,x)=>s+Math.abs(x.err),0)/a.length,max:Math.max(...a.map(x=>Math.abs(x.err))),same:a.filter(x=>pal(x.D)===pal(x.l)).length});}
for(let p of [0,39+55/60,55])for(let q of [0,90,180,270]){let a=[];for(let k=0;k<24;k++){let l=7.5+15*k,sun=event(l,0,p,false),moon=event(m(l+q,360),0,p,true);a.push(w(moon.theta-sun.theta)/15)}phaseGeo.push({p,elongation:q,min:Math.min(...a),max:Math.max(...a),meanAbs:a.reduce((s,x)=>s+Math.abs(x),0)/a.length})}
return {counts,phase,distinct:{n:distinct.length,min:Math.min(...distinct),max:Math.max(...distinct)},examples:[0,3,6,9].map(k=>{let s=10,l=m(s-k,12),h=3;return {delta:30*k,sun:B[s],moon:B[l],M:B[m(s+3-h,12)],S:B[m(l+9-h,12)],O:B[m(s+9-h,12)],L:B[l]}}),geo,phaseGeo};
}
console.log(JSON.stringify(run(),null,2))
```
## 输出
```json
{
  "counts": {
    "n": 1728,
    "dualOpp": 144,
    "dualLunar": 144,
    "oppLunar": 144,
    "dualZiwei": 144
  },
  "phase": [
    {
      "delta": 0,
      "n": 144,
      "dualOpp": 144,
      "bodyMinusOpp": [
        0
      ]
    },
    {
      "delta": 30,
      "n": 144,
      "dualOpp": 0,
      "bodyMinusOpp": [
        11
      ]
    },
    {
      "delta": 60,
      "n": 144,
      "dualOpp": 0,
      "bodyMinusOpp": [
        10
      ]
    },
    {
      "delta": 90,
      "n": 144,
      "dualOpp": 0,
      "bodyMinusOpp": [
        9
      ]
    },
    {
      "delta": 120,
      "n": 144,
      "dualOpp": 0,
      "bodyMinusOpp": [
        8
      ]
    },
    {
      "delta": 150,
      "n": 144,
      "dualOpp": 0,
      "bodyMinusOpp": [
        7
      ]
    },
    {
      "delta": 180,
      "n": 144,
      "dualOpp": 0,
      "bodyMinusOpp": [
        6
      ]
    },
    {
      "delta": 210,
      "n": 144,
      "dualOpp": 0,
      "bodyMinusOpp": [
        5
      ]
    },
    {
      "delta": 240,
      "n": 144,
      "dualOpp": 0,
      "bodyMinusOpp": [
        4
      ]
    },
    {
      "delta": 270,
      "n": 144,
      "dualOpp": 0,
      "bodyMinusOpp": [
        3
      ]
    },
    {
      "delta": 300,
      "n": 144,
      "dualOpp": 0,
      "bodyMinusOpp": [
        2
      ]
    },
    {
      "delta": 330,
      "n": 144,
      "dualOpp": 0,
      "bodyMinusOpp": [
        1
      ]
    }
  ],
  "distinct": {
    "n": 144,
    "min": 12,
    "max": 12
  },
  "examples": [
    {
      "delta": 0,
      "sun": "戌",
      "moon": "戌",
      "M": "戌",
      "S": "辰",
      "O": "辰",
      "L": "戌"
    },
    {
      "delta": 90,
      "sun": "戌",
      "moon": "未",
      "M": "戌",
      "S": "丑",
      "O": "辰",
      "L": "未"
    },
    {
      "delta": 180,
      "sun": "戌",
      "moon": "辰",
      "M": "戌",
      "S": "戌",
      "O": "辰",
      "L": "辰"
    },
    {
      "delta": 270,
      "sun": "戌",
      "moon": "丑",
      "M": "戌",
      "S": "未",
      "O": "辰",
      "L": "丑"
    }
  ],
  "geo": [
    {
      "p": 0,
      "b": -5,
      "n": 24,
      "MAE": 1.3917745259558767,
      "max": 2.1706950928851256,
      "same": 24
    },
    {
      "p": 0,
      "b": 0,
      "n": 24,
      "MAE": 4.736951571734001e-15,
      "max": 1.1368683772161603e-13,
      "same": 24
    },
    {
      "p": 0,
      "b": 5,
      "n": 24,
      "MAE": 1.3917745259558718,
      "max": 2.1706950928851256,
      "same": 24
    },
    {
      "p": 20,
      "b": -5,
      "n": 24,
      "MAE": 2.1948361371748413,
      "max": 4.759019819222658,
      "same": 24
    },
    {
      "p": 20,
      "b": 0,
      "n": 24,
      "MAE": 9.473903143468002e-15,
      "max": 1.1368683772161603e-13,
      "same": 24
    },
    {
      "p": 20,
      "b": 5,
      "n": 24,
      "MAE": 2.194836137174813,
      "max": 4.759019819222544,
      "same": 24
    },
    {
      "p": 30.25,
      "b": -5,
      "n": 24,
      "MAE": 3.5132160795231187,
      "max": 6.852577947224063,
      "same": 24
    },
    {
      "p": 30.25,
      "b": 0,
      "n": 24,
      "MAE": 4.736951571734001e-15,
      "max": 1.1368683772161603e-13,
      "same": 24
    },
    {
      "p": 30.25,
      "b": 5,
      "n": 24,
      "MAE": 3.513216079523062,
      "max": 6.8525779472238355,
      "same": 24
    },
    {
      "p": 34.8,
      "b": -5,
      "n": 24,
      "MAE": 4.28530378852291,
      "max": 8.143400761287012,
      "same": 21
    },
    {
      "p": 34.8,
      "b": 0,
      "n": 24,
      "MAE": 9.473903143468002e-15,
      "max": 1.1368683772161603e-13,
      "same": 24
    },
    {
      "p": 34.8,
      "b": 5,
      "n": 24,
      "MAE": 4.2853037885228575,
      "max": 8.143400761287012,
      "same": 21
    },
    {
      "p": 39.916666666666664,
      "b": -5,
      "n": 24,
      "MAE": 5.352196550531839,
      "max": 10.063303636788078,
      "same": 21
    },
    {
      "p": 39.916666666666664,
      "b": 0,
      "n": 24,
      "MAE": 9.473903143468002e-15,
      "max": 1.1368683772161603e-13,
      "same": 24
    },
    {
      "p": 39.916666666666664,
      "b": 5,
      "n": 24,
      "MAE": 5.352196550531787,
      "max": 10.06330363678785,
      "same": 21
    },
    {
      "p": 55,
      "b": -5,
      "n": 24,
      "MAE": 12.207220823014785,
      "max": 25.44332770091262,
      "same": 14
    },
    {
      "p": 55,
      "b": 0,
      "n": 24,
      "MAE": 1.8947806286936004e-14,
      "max": 2.2737367544323206e-13,
      "same": 24
    },
    {
      "p": 55,
      "b": 5,
      "n": 24,
      "MAE": 12.207220823014774,
      "max": 25.443327700912505,
      "same": 14
    }
  ],
  "phaseGeo": [
    {
      "p": 0,
      "elongation": 0,
      "min": -12,
      "max": 11.999999999999996,
      "meanAbs": 12
    },
    {
      "p": 0,
      "elongation": 90,
      "min": -6.319105830789534,
      "max": -5.680894169210466,
      "meanAbs": 6
    },
    {
      "p": 0,
      "elongation": 180,
      "min": -7.579122514774402e-15,
      "max": 7.579122514774402e-15,
      "meanAbs": 6.315935428978669e-16
    },
    {
      "p": 0,
      "elongation": 270,
      "min": 5.680894169210471,
      "max": 6.319105830789529,
      "meanAbs": 5.999999999999999
    },
    {
      "p": 39.916666666666664,
      "elongation": 0,
      "min": -11.666791661563286,
      "max": 11.66679166156329,
      "meanAbs": 10.251733878466855
    },
    {
      "p": 39.916666666666664,
      "elongation": 90,
      "min": -7.566505774267853,
      "max": -3.7952825641530885,
      "meanAbs": 5.999999999999999
    },
    {
      "p": 39.916666666666664,
      "elongation": 180,
      "min": 0,
      "max": 7.579122514774402e-15,
      "meanAbs": 3.1579677144893343e-16
    },
    {
      "p": 39.916666666666664,
      "elongation": 270,
      "min": 3.7952825641530885,
      "max": 7.566505774267853,
      "meanAbs": 6
    },
    {
      "p": 55,
      "elongation": 0,
      "min": -11.43085517300833,
      "max": 11.43085517300833,
      "meanAbs": 8.915963082646295
    },
    {
      "p": 55,
      "elongation": 90,
      "min": -8.9728368483903,
      "max": -2.388951490030642,
      "meanAbs": 5.999999999999999
    },
    {
      "p": 55,
      "elongation": 180,
      "min": -7.579122514774402e-15,
      "max": 7.579122514774402e-15,
      "meanAbs": 6.315935428978669e-16
    },
    {
      "p": 55,
      "elongation": 270,
      "min": 2.388951490030642,
      "max": 8.9728368483903,
      "meanAbs": 6
    }
  ]
}
```
## 状态与留出
本轮未取得古代身宫具体实例、精确方向及非均匀中国升时表；未校古刻。下一节点优先从同一部书及果老/琴堂早本搜明确日月宫度、生时、身宫结果的独立留出；区分真实月相与农历日/月标签、日月对称公式与阿拉伯/希腊点、紫微命身宫。其余GZ479缺口保留。E4不升格/E5 OPEN，CLI/CI/P1–P8 NOT_RUN（V8实际实验不等独立CLI）。本轮根状态/research-log成功读取为大型历史文件，未覆盖，按README根文件说明以分支最新独立状态增量接续。main/master冻结。
