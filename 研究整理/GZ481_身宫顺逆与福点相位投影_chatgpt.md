# GZ481 身宫方向分离、福点对照与宫内量化门禁
2026-12-02；前驱 67cca272757ca2e0f670f8657e6fbeba729c4e5a；用户长期规范《全球历法与天文算法逆向研究方法规范》§14及长期记忆凭证已回读。
## evidence_status（本轮实际可见网页）
1. 识典《新刻星平总会命海全编》卷1 https://www.shidianguji.com/book/HY1442/chapter/1lboqg59p8pia L7–17、124–127（turn227181view0）：“太阳宫起，生时顺𢾗至卯止，即是命宫”“太阴宫起，生时，逆𢾗至酉止，即是身宫”；L125再述两法、太阳周天图/量天总尺，L127昼生看命度主夜生看身度主。署薛承爱遗稿、夏青山编集、陈奇泉梓行；具体刊年未核、未看原刻图。算准网《星平会海》卷1 https://www.suanzhun.net/book/1440.html L77–88（turn428445view0）同文，文本可能共享来源，不作两个独立传统计数。原文明确顺逆异词，但未给完整数字例，须区分时支计数与天盘实际移动方向；GZ480同向候选不得升为历史定论，反向亦为竞争模型。
2. 《星学大成》卷6 CTP条10 https://ctext.org/wiki.pl?chapter=363035&if=en&remap=gb （turn560059search9）搜索摘录太阳数卯、太阴数酉，打开失败turn532210view1；卷30 CTP条26、28 https://ctext.org/wiki.pl?chapter=676925&if=gb （turn406110search0）搜索摘录太阴所在即身宫、闰月依节气及望、正月朔室二月奎三月胃四月觜五月鬼六月星七月翼八月亢九月房十月尾十一月斗十二月虚；镜像 https://wk.100ke.info/zh/星學大成_(四庫全書本)/卷30 （turn406110search5）搜索明确晦朔同太阳宫、望相对，打开失败turn532210view0。月朔起宿是近似月躔算法，不能当紫微单月序。卷23 https://zh.wikisource.org/zh-hans/星学大成_(四库全书本)/卷23 （turn467650search6）搜索摘录三日月行四十度，同月同时异日身宫可异；本轮未核全卷。
3. 《张果星宗》电子整理 https://www.mingyisidao.cn/classics/bazi/张果星宗/ L893–900（turn532210view2）：丙辰生人“安命在丑月，身在子”，整理译作命丑身子，若丑月原为丑宫，固定对宫应未，构成反例；无日月位置及生时，原字“月”不改、原刻未核。戊寅正月巳时命酉、甲戌十月丑时命寅、庚辰四月卯时命酉仅有月份和时辰及命宫，缺具体日期/月将，不能作为独立完整身宫输入输出。未取得足够锁定读取方向的中国古盘。
4. Ptolemy Tetrabiblos III.10 Robbins 英译 https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Ptolemy/Tetrabiblos/3B%2A.html L28、103–115（turn496563view0）日夜同向F=A+L−S；校注明确相位保持、部分抄本后注方向歧义；IV.2 https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Ptolemy/Tetrabiblos/4A%2A.html （turn560059search0）搜索同法。Valens Anthology II.3 https://zodiac.stream/library/valens/28-3-on-the-lot-of-fortune-and-the-house-master/ L5–7（turn496563view1）；IV.14? 不强定卷号，标题14及原网页 https://zodiac.stream/library/valens/80-14-on-the-lot-of-fortune-for-the-topic-about-life-with-an-example-in/ L5–29（turn406110view0）夜间月在地平上用反向，月没后正向（不可简化为全天夜反转）；两个明示福点宫例。II.26 https://zodiac.stream/library/valens/51-26-examples-of-the-places-set-forth/ L32–38（turn406110view1）日月及ASC、太阳与福点同宫，作为第三例。II.19 https://zodiac.stream/library/valens/44-19-on-the-lot-of-fortune-and-of-the-daimon-toward-happiness-and-the-turning-away-of-actions/ L4（turn406110view2）Fortune关联身体、Daimon关联心智行动，语义相近不证明传承。Zodiac Stream现代译本，未核希腊手稿、Riley全文。
5. al-Biruni 1029《占星术入门》§476，Houlding依Wright1934整理 https://www.skyscript.co.uk/alparts.html L23–35、210（turn467650view0）三点算子及夜间互换，Fortune=A+L−S昼、A+S−L夜；Spirit相反。此为译文及现代公式整理，未核原阿/波斯文或PDF。GitHub search_commits“福点”返回Claude-A旧线索（34927c33ecb0f4faa0e0fd26fa1cb1e47a79f7c8、d352de50e4d441992ef135b1009517ff0035e946等），未全面去重研究分支，不声称首次发现全球福点公式。
## reference_frame（§14）
| 字段 | 中国命身候选 | 希腊/阿拉伯福点候选 |
|---|---|---|
| physical_cycle | 太阳周年/月球运动/日周 | 日月相位/日周 |
| observer | 地心天体宫代理+离散地盘 | 地心黄道日月+地平ASC |
| plane | 黄道宫与地盘支环 | 黄道，ASC由地平交点定义 |
| zero | 子0、白羊戌；卯3酉9 | 春分白羊0；ASC作为投射锚 |
| epoch | 历史宿界/古刊纪元UNKNOWN，形式实验无历元 | 文本传统各异，实际历史星历UNKNOWN |
| orientation | 黄经增支减；时支增；正逆相对步长待核 | 黄经增正，支编码反射；正负相位各立 |
| timescale | 等时支候选，古刻/日界UNKNOWN | ASC实际时标未在文本例给出 |
| angle_unit | 12宫号，无古度重建 | 现代度及宫号 |
| partition | 12等宫、12等时；历史宫宿界另核 | 连续度 vs 整宫分开 |
| site | 真实地点UNKNOWN | 例的真实经纬、月高度UNKNOWN |
| boundary | 左闭右开；卯酉固定候选 | 左闭右开；昼夜按太阳高度，Valens另月高度；样本无精确高度 |
| corrections | 仅改相对读取方向；不套日出/岁差 | 昼夜相位翻转、宫内进位单独试验 |
| encoding | Js,Jm,h→M, P,N | A,L,S→F,G；统一反射到支号后比较 |
| output_semantics | 命宫/身宫标签、非真实月落 | derived point，非天体/身宫本身 |
| evidence | 古籍电子、未核古刻及完整身宫实例 | 古文现代译本及3个整宫例；非历史观测验证 |
## correction_ledger
C1 固定GZ480命宫M=s+3−h，同向P=l+9−h，反向N=l+h−9（只在相对步长反向的解释下），皆mod12。1728组合，P=N 288仅卯酉；对宫/太阴直接各自偶合144。固定独立方向，F=M+l−s,G=M+s−l（同向/反向福点，以支号反射仍成立）。P=F+6 1728/1728，N=F+6 288/1728；P/G+6、N/G+6各288；N+M=s+l+6恒等1728。不能把P的全中称古法已确证，明确顺逆文本使N必须保留。历史词“逆数”若时位与宫位同时逆遍历则相对读向不变，须求带图/数值留出。
C2 3条Valens独立于中国模型的整宫文例：日巨蟹月双鱼ASC双鱼福点巨蟹；日宝瓶月室女ASC室女福点宝瓶；日双鱼月天秤ASC狮子福点双鱼（第三由日与福点同宫）。正向1/3，反向2/3；太阳相对ASC整宫偏移4、5、7作为夜夜昼代理给3/3。真实月在地平上/下及宫内度不可由此确定，尤其前两月同ASC；不宣称独立验证Valens月没切换。非真实出生星历验证。
C3 整宫量化不交换：以白羊0顺黄经，独立遍历ASC/太阳/月亮各12宫×宫内5/15/25°，46656个形式组合；先连续运算后分箱vs先分箱再相加，32832同，±1宫各6912，其余0。非真实分布概率。整宫代数100%不等连续精确坐标100%。
C4 中国部分命例：原“丑月”条件解作丑宫，命对宫未非子；不据现代译文修史。卷30月朔起宿及闰月/望校正作下一轮独立月躔重建输入，不混农历月号与真实月宫。
## 实际V8
```js
function run(){
 const m=(x,n)=>(x%n+n)%n;
 let totals={n:0,plusMinus:0,plusFortOpp:0,minusFortOpp:0,plusNightOpp:0,minusNightOpp:0,minusReflect:0,plusOppM:0,minusOppM:0,plusMoon:0,minusMoon:0};
 let byH=Array.from({length:12},(_,h)=>({h,n:0,same:0,plusOppM:0,minusOppM:0}));
 for(let s=0;s<12;s++)for(let l=0;l<12;l++)for(let h=0;h<12;h++){let A=m(s+3-h,12),P=m(l+9-h,12),N=m(l+h-9,12),F=m(A+l-s,12),G=m(A+s-l,12),O=m(A+6,12);totals.n++;totals.plusMinus+=+(P===N);totals.plusFortOpp+=+(P===m(F+6,12));totals.minusFortOpp+=+(N===m(F+6,12));totals.plusNightOpp+=+(P===m(G+6,12));totals.minusNightOpp+=+(N===m(G+6,12));totals.minusReflect+=+(m(A+N-s-l,12)===6);totals.plusOppM+=+(P===O);totals.minusOppM+=+(N===O);totals.plusMoon+=+(P===l);totals.minusMoon+=+(N===l);let x=byH[h];x.n++;x.same+=+(P===N);x.plusOppM+=+(P===O);x.minusOppM+=+(N===O)}
 let quant={n:0,same:0,minus:0,plus:0,other:0};
 for(let a=0;a<12;a++)for(let s=0;s<12;s++)for(let l=0;l<12;l++)for(let aa of [5,15,25])for(let ss of [5,15,25])for(let ll of [5,15,25]){let F=Math.floor(m(30*(a+l-s)+aa+ll-ss,360)/30),D=m(a+l-s,12),diff=m(F-D,12);quant.n++;quant.same+=+(diff===0);quant.minus+=+(diff===11);quant.plus+=+(diff===1);quant.other+=+(![0,1,11].includes(diff));}
 const Z="白羊 金牛 双子 巨蟹 狮子 室女 天秤 天蝎 人马 摩羯 宝瓶 双鱼".split(" ");
 const examples=[{id:"Valens例1",s:3,l:11,a:11,obs:3},{id:"Valens例2",s:10,l:5,a:5,obs:10},{id:"Valens例3",s:11,l:6,a:4,obs:11}].map(x=>{let f=m(x.a+x.l-x.s,12),g=m(x.a+x.s-x.l,12);return {...x,day:Z[f],night:Z[g],observed:Z[x.obs],dayMatch:f===x.obs,nightMatch:g===x.obs,wholeSignSunOffset:m(x.s-x.a,12)}})
 const B="子丑寅卯辰巳午未申酉戌亥";let china={raw:"丙辰生人，安命在丑月，身在子",M:1,S:0,opposite:B[7],match:false};
 return {totals,byH,quant,examples,china};
}
console.log(JSON.stringify(run(),null,2))
```
## 实际输出
```json
{
  "totals": {
    "n": 1728,
    "plusMinus": 288,
    "plusFortOpp": 1728,
    "minusFortOpp": 288,
    "plusNightOpp": 288,
    "minusNightOpp": 288,
    "minusReflect": 1728,
    "plusOppM": 144,
    "minusOppM": 144,
    "plusMoon": 144,
    "minusMoon": 144
  },
  "byH": [
    {
      "h": 0,
      "n": 144,
      "same": 0,
      "plusOppM": 12,
      "minusOppM": 12
    },
    {
      "h": 1,
      "n": 144,
      "same": 0,
      "plusOppM": 12,
      "minusOppM": 12
    },
    {
      "h": 2,
      "n": 144,
      "same": 0,
      "plusOppM": 12,
      "minusOppM": 12
    },
    {
      "h": 3,
      "n": 144,
      "same": 144,
      "plusOppM": 12,
      "minusOppM": 12
    },
    {
      "h": 4,
      "n": 144,
      "same": 0,
      "plusOppM": 12,
      "minusOppM": 12
    },
    {
      "h": 5,
      "n": 144,
      "same": 0,
      "plusOppM": 12,
      "minusOppM": 12
    },
    {
      "h": 6,
      "n": 144,
      "same": 0,
      "plusOppM": 12,
      "minusOppM": 12
    },
    {
      "h": 7,
      "n": 144,
      "same": 0,
      "plusOppM": 12,
      "minusOppM": 12
    },
    {
      "h": 8,
      "n": 144,
      "same": 0,
      "plusOppM": 12,
      "minusOppM": 12
    },
    {
      "h": 9,
      "n": 144,
      "same": 144,
      "plusOppM": 12,
      "minusOppM": 12
    },
    {
      "h": 10,
      "n": 144,
      "same": 0,
      "plusOppM": 12,
      "minusOppM": 12
    },
    {
      "h": 11,
      "n": 144,
      "same": 0,
      "plusOppM": 12,
      "minusOppM": 12
    }
  ],
  "quant": {
    "n": 46656,
    "same": 32832,
    "minus": 6912,
    "plus": 6912,
    "other": 0
  },
  "examples": [
    {
      "id": "Valens例1",
      "s": 3,
      "l": 11,
      "a": 11,
      "obs": 3,
      "day": "天蝎",
      "night": "巨蟹",
      "observed": "巨蟹",
      "dayMatch": false,
      "nightMatch": true,
      "wholeSignSunOffset": 4
    },
    {
      "id": "Valens例2",
      "s": 10,
      "l": 5,
      "a": 5,
      "obs": 10,
      "day": "白羊",
      "night": "宝瓶",
      "observed": "宝瓶",
      "dayMatch": false,
      "nightMatch": true,
      "wholeSignSunOffset": 5
    },
    {
      "id": "Valens例3",
      "s": 11,
      "l": 6,
      "a": 4,
      "obs": 11,
      "day": "双鱼",
      "night": "摩羯",
      "observed": "双鱼",
      "dayMatch": true,
      "nightMatch": false,
      "wholeSignSunOffset": 7
    }
  ],
  "china": {
    "raw": "丙辰生人，安命在丑月，身在子",
    "M": 1,
    "S": 0,
    "opposite": "未",
    "match": false
  }
}
```
## 状态
E4不升格/E5 OPEN；未完成中国独立古盘完整输入、宫内刻度/历史坐标、星平会海图及原刻方向、真实昼夜/月高度、印度太阳/月亮盘、紫微真实农历月；旧GZ480未闭项保留。CLI/CI/P1–P8 NOT_RUN，根历史状态/日志采用README独立增量，main/master冻结。