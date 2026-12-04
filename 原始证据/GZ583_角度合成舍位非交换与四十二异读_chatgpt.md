# GZ583 角度合成舍位非交换与四十二异读
2026-12-04 ChatGPT-Web｜SOURCE_REVIEW_ONLY
前驱 40cf5bc3a968192064becd89d52bf0872d035b0e；CI47298292356/job144923165904 success，23/23；12867 tracked，905候选898blob，unresolved0，preflight ba464654813262d10592e5a52a22add1460055474bc748eb702205fc830ccdd2，context 0aeec595744029d089f4a758032d01a400c84b354280353e10352aeb7d83b0aa（刊值）。实际解析前驱903和本次905完整semantic context，902同path/blob，新增2变化1无删除；实读主凭证6e812ad6727694051efd32dfecec6f932d96b319 RELATED、原证db7227ef75c7f71d73eae945fc2823905961db30 REUSE、原证2cd1dfcbb1cc0a360fb3fe59500d50040edb616c REUSE。继承固定905/905为旧关键词合同审核范围，不是新请求全文去重或生产授权。
## 本轮实读
宋68 https://zh.wikisource.org/zh-hans/宋史/卷068 L326–327/349/369–373，宋69 https://zh.wikisource.org/zh-hans/宋史/卷069 L219–226/320–340/393–399。L224明确两乘积各经元法及百除才相减，独立同历文本正控；L397小注紧随常日月分，可能只换该输入，不宜直接推广L224合同。L372进位倍之身外除之未注明具体数；L349/371身外除一，L219遇加除一遇减除三，不可简单视为恒定除数。L396仍未裁。
L222四十二：宋69、四库宋69 https://zh.wikisource.org/zh-hans/宋史_(四库全书本)/卷069、宋史新编 https://www.shidianguji.com/book/NA03873/chapter/1ktci66a7n9rm；古今图书集成历法典19 https://zh.wikisource.org/zh-hans/欽定古今圖書集成/曆象彙編/曆法典/第019卷 L624同42，而同名集成识典 https://www.shidianguji.com/mid-page/7597182453556363302 L12机器文字48。故记录电子异读，不能认定真实古刻异文或48正确。若42/48作为百分度常数差0.06古度，若原生分差6/10002=.000599880024古度，若度差6古度；均条件敏感性，不证单位来源。
## 实际V8静态穷举
D10002，A(x)=100floor(x/D)+floor((x mod D)/100)，B(x)=floor(100x/D)；x,y=0..10001；加法总100040004，减法限制x>=y总50025003，分别比较先合后换减先换后合。
加法 A delta -1:15150,0:51500004,+1:48524850；B 0:50030004,+1:50010000。减法 A -1:24522200,0:25502803；B -1:24875000,0:25150003。A反例x9900 y200，分别99+2=101，合成1度余98得100；B因floor和的性质绝不会出现负向加法差。A负向差来自真实元法进位与百除不统一；不据此确定实际舍位。全部核心代码：
```js
const D=10002;const A=x=>100*Math.floor(x/D)+Math.floor(((x%D)+D)%D/100), B=x=>Math.floor(100*x/D);const a=Array.from({length:2*D-1},(_,i)=>A(i)),b=Array.from({length:2*D-1},(_,i)=>B(i));let ap={},bp={},am={},bm={};function inc(o,d){o[d]=(o[d]||0)+1}for(let x=0;x<D;x++)for(let y=0;y<D;y++){inc(ap,a[x+y]-a[x]-a[y]);inc(bp,b[x+y]-b[x]-b[y]);if(x>=y){inc(am,a[x-y]-a[x]+a[y]);inc(bm,b[x-y]-b[x]+b[y])}}
```
未判974真实交食，非历史误差率；旧中盈A14634/B28845/V21529按D通度与原刊1度4632/2度8841/2度1525相容。下一优先42/48原影、L396正交分支和L372身外除位值例，追加针对新关键词检索；旧28算子51签名226现代行、L477/508/510及28缺尾OPEN，不新生产run、不转GZ584、E4无新增/E5 OPEN，根状态日志与main/master不动。
