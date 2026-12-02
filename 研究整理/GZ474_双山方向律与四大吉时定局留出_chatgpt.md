# GZ474 天乙方向律、双山归并与四大吉时表留出
2026-12-02；前驱 d35395909cb4832c9e784578a0e0ba93006dc715。
## 实际网页核验
- 《钦定协纪辨方书》卷7 https://zh.wikisource.org/zh-hans/钦定协纪辨方书_(四库全书本)/卷07 L151–172：四煞没与神藏煞没分层，乾亥双山同宫，乾巽是顺逆界，作者反对把乾置于戌宫侧；明确卯酉辰戌兼占昼夜，可能一天零/一/二天门时。双山法把奇位归后一支，非等分时段的唯一历史规定。卷34 https://www.zhonghuashu.com/wiki/钦定协纪辨方书_(四库全书本)/卷34 进一步指出赤道计时与地平方位不同，随纬度、季节改变，不能将24方位等同24真实时刻。
- 卷32 https://zh.wikisource.org/zh-hans/钦定协纪辨方书_(四库全书本)/卷32 L499–648 贵登天门时定局，L649–675 四大吉时定局完整电子表；识典 https://www.shidianguji.com/book/SK1619/chapter/1l9lm14wf7gv7 交叉参照，部分戊庚标题脱落。清代贵人表根据前者逐组阳阴贵记载读取（甲未丑、乙申子、丙酉亥、丁亥酉、戊丑未、己子申、庚丑未、辛寅午、壬卯巳、癸巳卯），与GZ473宋候选有六个日干昼夜互换（甲乙丙辛壬等，实际逐数组比较；五个，非六，见数组），不预设历代同表。该表电子文本有己作巳、大寒丙日“不六合”不明，排除后一单元，不默改。戊庚原文合并行扩展为两日干，非两条独立史料；原432格，431可判，扩展479。
- 《武经总要》六壬占法 https://www.chinese-classics.org/read/masters/wu-jing-zong-yao/045/0001 L35–53 天乙前五后六，背天门向地户、星隐为昼星出为夜；此电子本缺甲戊庚夜未、乙己有讹，末将天罡非天空异文保留，不据单本改宋表。景祐六壬神定经识典 https://www.shidianguji.com/book/CADAL01023818/chapter/1lqbpssl906x2 及CTP https://ctext.org/wiki.pl?chapter=3096771&if=gb 搜索及下卷文字见前后位次，未取得完整24奇位方向原文。《黄帝龙首经》 https://zh.wikisource.org/zh-hant/黃帝龍首經 检索未取得足以确定方向的直接句；《太乙金镜式经》本轮亦未取得直接对应证据。十二支顺逆候选亥至辰正、巳至戌反，晚出六壬存验现代整理 https://www.mingyisidao.cn/classics/liuren/六壬存验/ 与卷7乾巽界文字相容，不能倒推全部宋例。
## 模型与限制
24环奇位归后一支 pi=ceil(h/2)mod12，竞争前支floor。若Q为12盘贵人，方向按Q亥..辰+、巳..戌−，时位天将索引e*(pi(h)−Q) mod12。乾/亥同宫且正向，巽/巳同宫且反向；改前支会翻转乾巽方向。源表输出为时位所临天将，不是全部六凶将位置，不能与GZ473六克精确地址混比。双山阴阳门控用时支昼窗口[start,start+len)粗代理，固定窗口不等历史真实日出/星出。枚举108种固定模型，两表×两归并×9昼窗×3方向；最优分数为探索拟合而非盲测。季节模型每月用甲乙丙丁四行选择昼窗口（12候选，平手距卯至申最近再按起止），另六干留出；戊庚合行重复权重，报告展开格数，不当独立样本。源表手抄编码，未核原刻图，反例可来自异文、昼夜、抄录或模型失配，不据拟合纠正文献。五行克制层：清书双山符号允许丑/癸同宫，但丑土与癸水不相同，GZ473按单位置元素评分只适用于奇位而不能把偶支全部当同元素；原书解释是双山取八干四维之义，非改变地支本五行。
## 实际V8
```js
function run(){
const D="甲乙丙丁戊己庚辛壬癸", R="子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬",N=["天乙","螣蛇","朱雀","六合","勾陈","青龙","天空","白虎","太常","玄武","太阴","天后"],m=(x,n)=>(x%n+n)%n;
const src=[
"448a 339b 22a0 000a 22a8 b119 3397 4486 6668",
"3399 a2aa b1bb 111b 3399 222a 8488 7577 5557",
"42aa 91bb a000 022a 2488 1339 9577 8666 6448",
"1bb5 0008 b119 339b 5771 4480 666a 7559 3397",
"0000 b11b a22a 4488 6666 5577 7557 8448 22aa",
"711b 622a 5339 9577 b557 a666 0448 1339 91bb",
"22a8 3397 4486 6668 448a 7559 339b 22a0 000a",
"3399 8488 7577 5557 3399 4448 a2aa b1bb 111b",
"248a 9579 8668 6446 42a8 5337 91b9 a00a 0220",
"1771 266a 3559 7397 5bb5 62a6 4008 3119 b39b",
"0660 155b 244a 82a8 6006 71b7 5117 4228 a4aa",
"b55b 0440 13?b 91b9 7118 8007 6226 5337 9579"];
const old=[[1,0,11,11,1,0,1,6,5,5],[7,8,9,9,7,8,7,2,3,3]],qing=[[7,8,9,11,1,0,1,2,3,5],[1,0,11,9,7,8,7,6,5,3]],ids=[0,1,2,3,4,5,7,8,9],rows=[];
for(let i=0;i<12;i++){let j=11-i,hs=Array.from({length:24},(_,h)=>h).filter(h=>m(h-2*j,6)===1);src[i].split(" ").forEach((v,k)=>{for(let t=0;t<4;t++){if(v[t]==="?")continue;rows.push({i,j,d:ids[k],h:hs[t],obs:parseInt(v[t],16)});if(k===4)rows.push({i,j,d:6,h:hs[t],obs:parseInt(v[t],16)})}})}
function pred(x,table,proj,start,len,dir){let h=proj==="next"?Math.ceil(x.h/2)%12:Math.floor(x.h/2);let n=h>=start&&h<start+len?0:1;let q=m(h+table[n][x.d]-x.j,12),e=dir==="fixed"?1:dir==="rev"?-1:[11,0,1,2,3,4].includes(q)?1:-1;return m(e*(h-q),12)}
let scores=[];for(let [name,table] of [["Song",old],["Qing",qing]])for(let proj of ["next","prev"])for(let start of [2,3,4])for(let len of [6,7,8])for(let dir of ["standard","fixed","rev"]){let matches=rows.filter(x=>pred(x,table,proj,start,len,dir)===x.obs).length;scores.push({name,proj,start,len,dir,matches})}
scores.sort((a,b)=>b.matches-a.matches);
let best=scores[0],canonical=scores.find(x=>x.name==="Qing"&&x.proj==="next"&&x.start===3&&x.len===6&&x.dir==="standard"),oldCanonical=scores.find(x=>x.name==="Song"&&x.proj==="next"&&x.start===3&&x.len===6&&x.dir==="standard");
let seasonal=[];for(let i=0;i<12;i++){let group=rows.filter(x=>x.i===i),train=group.filter(x=>x.d<4),test=group.filter(x=>x.d>=4),cand=[];for(let start of [2,3,4])for(let len of [6,7,8,9]){let calc=x=>pred(x,qing,"next",start,len,"standard")===x.obs;cand.push({start,len,train:train.filter(calc).length,test:test.filter(calc).length,total:group.filter(calc).length})}
cand.sort((a,b)=>b.train-a.train||Math.abs(a.start-3)+Math.abs(a.len-6)-Math.abs(b.start-3)-Math.abs(b.len-6)||a.start-b.start||a.len-b.len);let chosen=cand[0],tied=cand.filter(x=>x.train===chosen.train);seasonal.push({i:i+1,n:group.length,trainN:train.length,testN:test.length,chosen,tied,oracle:Math.max(...cand.map(x=>x.total))})}
const pair=Array.from({length:24},(_,h)=>({label:R[h],next:Math.ceil(h/2)%12,prev:Math.floor(h/2),nextDir:[11,0,1,2,3,4].includes(Math.ceil(h/2)%12)?1:-1,prevDir:[11,0,1,2,3,4].includes(Math.floor(h/2))?1:-1})); 
const errors=rows.filter(x=>pred(x,qing,best.proj,best.start,best.len,best.dir)!==x.obs).map(x=>({month:x.i+1,stem:D[x.d],time:R[x.h],source:N[x.obs],model:N[pred(x,qing,best.proj,best.start,best.len,best.dir)]}));
return {src,old,qing,n:rows.length,compressed:431,scores,best,canonical,oldCanonical,seasonal,seasonalTotal:seasonal.reduce((s,x)=>s+x.chosen.total,0),holdout:seasonal.reduce((s,x)=>s+x.chosen.test,0),holdoutN:seasonal.reduce((s,x)=>s+x.testN,0),train:seasonal.reduce((s,x)=>s+x.chosen.train,0),trainN:seasonal.reduce((s,x)=>s+x.trainN,0),oracle:seasonal.reduce((s,x)=>s+x.oracle,0),pair,errors};
}
console.log(JSON.stringify(run(),null,2))
```
## 实际输出
```json
{
 "src": [
  "448a 339b 22a0 000a 22a8 b119 3397 4486 6668",
  "3399 a2aa b1bb 111b 3399 222a 8488 7577 5557",
  "42aa 91bb a000 022a 2488 1339 9577 8666 6448",
  "1bb5 0008 b119 339b 5771 4480 666a 7559 3397",
  "0000 b11b a22a 4488 6666 5577 7557 8448 22aa",
  "711b 622a 5339 9577 b557 a666 0448 1339 91bb",
  "22a8 3397 4486 6668 448a 7559 339b 22a0 000a",
  "3399 8488 7577 5557 3399 4448 a2aa b1bb 111b",
  "248a 9579 8668 6446 42a8 5337 91b9 a00a 0220",
  "1771 266a 3559 7397 5bb5 62a6 4008 3119 b39b",
  "0660 155b 244a 82a8 6006 71b7 5117 4228 a4aa",
  "b55b 0440 13?b 91b9 7118 8007 6226 5337 9579"
 ],
 "old": [
  [
   1,
   0,
   11,
   11,
   1,
   0,
   1,
   6,
   5,
   5
  ],
  [
   7,
   8,
   9,
   9,
   7,
   8,
   7,
   2,
   3,
   3
  ]
 ],
 "qing": [
  [
   7,
   8,
   9,
   11,
   1,
   0,
   1,
   2,
   3,
   5
  ],
  [
   1,
   0,
   11,
   9,
   7,
   8,
   7,
   6,
   5,
   3
  ]
 ],
 "n": 479,
 "compressed": 431,
 "scores": [
  {
   "name": "Qing",
   "proj": "next",
   "start": 3,
   "len": 8,
   "dir": "standard",
   "matches": 428
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 3,
   "len": 7,
   "dir": "standard",
   "matches": 425
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 2,
   "len": 8,
   "dir": "standard",
   "matches": 411
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 4,
   "len": 7,
   "dir": "standard",
   "matches": 408
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 4,
   "len": 8,
   "dir": "standard",
   "matches": 408
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 4,
   "len": 6,
   "dir": "standard",
   "matches": 405
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 3,
   "len": 6,
   "dir": "standard",
   "matches": 385
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 2,
   "len": 7,
   "dir": "standard",
   "matches": 371
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 2,
   "len": 8,
   "dir": "standard",
   "matches": 371
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 2,
   "len": 7,
   "dir": "standard",
   "matches": 370
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 3,
   "len": 7,
   "dir": "standard",
   "matches": 357
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 3,
   "len": 8,
   "dir": "standard",
   "matches": 357
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 3,
   "len": 6,
   "dir": "standard",
   "matches": 356
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 2,
   "len": 6,
   "dir": "standard",
   "matches": 338
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 2,
   "len": 6,
   "dir": "standard",
   "matches": 336
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 4,
   "len": 6,
   "dir": "standard",
   "matches": 323
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 4,
   "len": 7,
   "dir": "standard",
   "matches": 323
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 4,
   "len": 8,
   "dir": "standard",
   "matches": 289
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 2,
   "len": 6,
   "dir": "standard",
   "matches": 265
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 3,
   "len": 8,
   "dir": "standard",
   "matches": 263
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 4,
   "len": 7,
   "dir": "standard",
   "matches": 263
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 4,
   "len": 8,
   "dir": "standard",
   "matches": 263
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 2,
   "len": 7,
   "dir": "standard",
   "matches": 262
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 2,
   "len": 8,
   "dir": "standard",
   "matches": 262
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 3,
   "len": 6,
   "dir": "standard",
   "matches": 260
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 3,
   "len": 7,
   "dir": "standard",
   "matches": 260
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 4,
   "len": 6,
   "dir": "standard",
   "matches": 260
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 3,
   "len": 8,
   "dir": "rev",
   "matches": 251
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 2,
   "len": 8,
   "dir": "rev",
   "matches": 251
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 2,
   "len": 8,
   "dir": "rev",
   "matches": 249
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 3,
   "len": 7,
   "dir": "rev",
   "matches": 249
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 2,
   "len": 7,
   "dir": "rev",
   "matches": 249
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 2,
   "len": 8,
   "dir": "fixed",
   "matches": 246
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 3,
   "len": 7,
   "dir": "fixed",
   "matches": 246
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 3,
   "len": 8,
   "dir": "fixed",
   "matches": 246
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 2,
   "len": 7,
   "dir": "fixed",
   "matches": 246
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 2,
   "len": 8,
   "dir": "fixed",
   "matches": 246
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 4,
   "len": 7,
   "dir": "rev",
   "matches": 238
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 3,
   "len": 7,
   "dir": "rev",
   "matches": 238
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 4,
   "len": 8,
   "dir": "rev",
   "matches": 237
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 3,
   "len": 8,
   "dir": "rev",
   "matches": 237
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 4,
   "len": 6,
   "dir": "rev",
   "matches": 236
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 3,
   "len": 6,
   "dir": "rev",
   "matches": 236
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 4,
   "len": 8,
   "dir": "fixed",
   "matches": 235
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 3,
   "len": 8,
   "dir": "fixed",
   "matches": 235
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 4,
   "len": 6,
   "dir": "fixed",
   "matches": 234
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 4,
   "len": 7,
   "dir": "fixed",
   "matches": 234
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 3,
   "len": 6,
   "dir": "fixed",
   "matches": 234
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 3,
   "len": 7,
   "dir": "fixed",
   "matches": 234
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 4,
   "len": 8,
   "dir": "standard",
   "matches": 226
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 2,
   "len": 7,
   "dir": "rev",
   "matches": 225
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 3,
   "len": 6,
   "dir": "rev",
   "matches": 225
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 2,
   "len": 6,
   "dir": "rev",
   "matches": 225
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 4,
   "len": 6,
   "dir": "standard",
   "matches": 224
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 4,
   "len": 7,
   "dir": "standard",
   "matches": 224
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 3,
   "len": 7,
   "dir": "standard",
   "matches": 222
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 3,
   "len": 8,
   "dir": "standard",
   "matches": 222
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 2,
   "len": 7,
   "dir": "fixed",
   "matches": 222
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 3,
   "len": 6,
   "dir": "fixed",
   "matches": 222
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 2,
   "len": 6,
   "dir": "fixed",
   "matches": 222
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 2,
   "len": 6,
   "dir": "standard",
   "matches": 221
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 3,
   "len": 6,
   "dir": "standard",
   "matches": 221
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 2,
   "len": 8,
   "dir": "standard",
   "matches": 220
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 2,
   "len": 7,
   "dir": "standard",
   "matches": 219
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 4,
   "len": 6,
   "dir": "rev",
   "matches": 215
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 4,
   "len": 7,
   "dir": "rev",
   "matches": 214
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 2,
   "len": 6,
   "dir": "rev",
   "matches": 212
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 4,
   "len": 7,
   "dir": "fixed",
   "matches": 212
  },
  {
   "name": "Qing",
   "proj": "next",
   "start": 2,
   "len": 6,
   "dir": "fixed",
   "matches": 211
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 4,
   "len": 6,
   "dir": "fixed",
   "matches": 211
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 4,
   "len": 8,
   "dir": "rev",
   "matches": 191
  },
  {
   "name": "Qing",
   "proj": "prev",
   "start": 4,
   "len": 8,
   "dir": "fixed",
   "matches": 189
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 3,
   "len": 8,
   "dir": "rev",
   "matches": 161
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 2,
   "len": 8,
   "dir": "rev",
   "matches": 161
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 4,
   "len": 6,
   "dir": "rev",
   "matches": 161
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 4,
   "len": 8,
   "dir": "rev",
   "matches": 161
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 4,
   "len": 7,
   "dir": "rev",
   "matches": 160
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 3,
   "len": 7,
   "dir": "rev",
   "matches": 160
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 4,
   "len": 7,
   "dir": "rev",
   "matches": 160
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 4,
   "len": 8,
   "dir": "fixed",
   "matches": 160
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 2,
   "len": 7,
   "dir": "rev",
   "matches": 159
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 2,
   "len": 8,
   "dir": "rev",
   "matches": 159
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 3,
   "len": 6,
   "dir": "rev",
   "matches": 159
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 3,
   "len": 7,
   "dir": "rev",
   "matches": 159
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 4,
   "len": 8,
   "dir": "rev",
   "matches": 159
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 2,
   "len": 6,
   "dir": "rev",
   "matches": 159
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 2,
   "len": 7,
   "dir": "rev",
   "matches": 159
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 3,
   "len": 8,
   "dir": "rev",
   "matches": 159
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 4,
   "len": 7,
   "dir": "fixed",
   "matches": 159
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 2,
   "len": 6,
   "dir": "fixed",
   "matches": 158
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 2,
   "len": 6,
   "dir": "rev",
   "matches": 158
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 4,
   "len": 6,
   "dir": "rev",
   "matches": 158
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 4,
   "len": 8,
   "dir": "fixed",
   "matches": 158
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 3,
   "len": 6,
   "dir": "rev",
   "matches": 158
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 3,
   "len": 8,
   "dir": "fixed",
   "matches": 158
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 4,
   "len": 6,
   "dir": "fixed",
   "matches": 158
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 2,
   "len": 7,
   "dir": "fixed",
   "matches": 157
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 2,
   "len": 8,
   "dir": "fixed",
   "matches": 157
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 3,
   "len": 6,
   "dir": "fixed",
   "matches": 157
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 3,
   "len": 7,
   "dir": "fixed",
   "matches": 157
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 3,
   "len": 8,
   "dir": "fixed",
   "matches": 157
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 4,
   "len": 6,
   "dir": "fixed",
   "matches": 157
  },
  {
   "name": "Song",
   "proj": "next",
   "start": 4,
   "len": 7,
   "dir": "fixed",
   "matches": 157
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 2,
   "len": 6,
   "dir": "fixed",
   "matches": 157
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 2,
   "len": 7,
   "dir": "fixed",
   "matches": 157
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 2,
   "len": 8,
   "dir": "fixed",
   "matches": 157
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 3,
   "len": 6,
   "dir": "fixed",
   "matches": 157
  },
  {
   "name": "Song",
   "proj": "prev",
   "start": 3,
   "len": 7,
   "dir": "fixed",
   "matches": 157
  }
 ],
 "best": {
  "name": "Qing",
  "proj": "next",
  "start": 3,
  "len": 8,
  "dir": "standard",
  "matches": 428
 },
 "canonical": {
  "name": "Qing",
  "proj": "next",
  "start": 3,
  "len": 6,
  "dir": "standard",
  "matches": 385
 },
 "oldCanonical": {
  "name": "Song",
  "proj": "next",
  "start": 3,
  "len": 6,
  "dir": "standard",
  "matches": 260
 },
 "seasonal": [
  {
   "i": 1,
   "n": 40,
   "trainN": 16,
   "testN": 24,
   "chosen": {
    "start": 3,
    "len": 7,
    "train": 16,
    "test": 24,
    "total": 40
   },
   "tied": [
    {
     "start": 3,
     "len": 7,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 2,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 2,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    }
   ],
   "oracle": 40
  },
  {
   "i": 2,
   "n": 40,
   "trainN": 16,
   "testN": 24,
   "chosen": {
    "start": 3,
    "len": 6,
    "train": 16,
    "test": 24,
    "total": 40
   },
   "tied": [
    {
     "start": 3,
     "len": 6,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 7,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 6,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 7,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    }
   ],
   "oracle": 40
  },
  {
   "i": 3,
   "n": 40,
   "trainN": 16,
   "testN": 24,
   "chosen": {
    "start": 3,
    "len": 8,
    "train": 16,
    "test": 24,
    "total": 40
   },
   "tied": [
    {
     "start": 3,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 7,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 2,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    }
   ],
   "oracle": 40
  },
  {
   "i": 4,
   "n": 40,
   "trainN": 16,
   "testN": 24,
   "chosen": {
    "start": 3,
    "len": 7,
    "train": 16,
    "test": 24,
    "total": 40
   },
   "tied": [
    {
     "start": 3,
     "len": 7,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 2,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 2,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    }
   ],
   "oracle": 40
  },
  {
   "i": 5,
   "n": 40,
   "trainN": 16,
   "testN": 24,
   "chosen": {
    "start": 2,
    "len": 7,
    "train": 12,
    "test": 18,
    "total": 30
   },
   "tied": [
    {
     "start": 2,
     "len": 7,
     "train": 12,
     "test": 18,
     "total": 30
    },
    {
     "start": 2,
     "len": 8,
     "train": 12,
     "test": 18,
     "total": 30
    },
    {
     "start": 3,
     "len": 9,
     "train": 12,
     "test": 18,
     "total": 30
    },
    {
     "start": 4,
     "len": 8,
     "train": 12,
     "test": 18,
     "total": 30
    },
    {
     "start": 2,
     "len": 9,
     "train": 12,
     "test": 18,
     "total": 30
    },
    {
     "start": 4,
     "len": 9,
     "train": 12,
     "test": 18,
     "total": 30
    }
   ],
   "oracle": 30
  },
  {
   "i": 6,
   "n": 40,
   "trainN": 16,
   "testN": 24,
   "chosen": {
    "start": 3,
    "len": 8,
    "train": 16,
    "test": 24,
    "total": 40
   },
   "tied": [
    {
     "start": 3,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 7,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 2,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    }
   ],
   "oracle": 40
  },
  {
   "i": 7,
   "n": 40,
   "trainN": 16,
   "testN": 24,
   "chosen": {
    "start": 3,
    "len": 7,
    "train": 16,
    "test": 24,
    "total": 40
   },
   "tied": [
    {
     "start": 3,
     "len": 7,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 2,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 2,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    }
   ],
   "oracle": 40
  },
  {
   "i": 8,
   "n": 40,
   "trainN": 16,
   "testN": 24,
   "chosen": {
    "start": 3,
    "len": 6,
    "train": 16,
    "test": 24,
    "total": 40
   },
   "tied": [
    {
     "start": 3,
     "len": 6,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 7,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 6,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 7,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    }
   ],
   "oracle": 40
  },
  {
   "i": 9,
   "n": 40,
   "trainN": 16,
   "testN": 24,
   "chosen": {
    "start": 3,
    "len": 6,
    "train": 16,
    "test": 24,
    "total": 40
   },
   "tied": [
    {
     "start": 3,
     "len": 6,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 2,
     "len": 6,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 3,
     "len": 7,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 6,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 2,
     "len": 7,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 2,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    }
   ],
   "oracle": 40
  },
  {
   "i": 10,
   "n": 40,
   "trainN": 16,
   "testN": 24,
   "chosen": {
    "start": 4,
    "len": 6,
    "train": 16,
    "test": 24,
    "total": 40
   },
   "tied": [
    {
     "start": 4,
     "len": 6,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 7,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 8,
     "train": 16,
     "test": 24,
     "total": 40
    },
    {
     "start": 4,
     "len": 9,
     "train": 16,
     "test": 24,
     "total": 40
    }
   ],
   "oracle": 40
  },
  {
   "i": 11,
   "n": 40,
   "trainN": 16,
   "testN": 24,
   "chosen": {
    "start": 3,
    "len": 6,
    "train": 16,
    "test": 23,
    "total": 39
   },
   "tied": [
    {
     "start": 3,
     "len": 6,
     "train": 16,
     "test": 23,
     "total": 39
    },
    {
     "start": 3,
     "len": 7,
     "train": 16,
     "test": 23,
     "total": 39
    },
    {
     "start": 4,
     "len": 6,
     "train": 16,
     "test": 23,
     "total": 39
    },
    {
     "start": 3,
     "len": 8,
     "train": 16,
     "test": 23,
     "total": 39
    },
    {
     "start": 4,
     "len": 7,
     "train": 16,
     "test": 23,
     "total": 39
    }
   ],
   "oracle": 39
  },
  {
   "i": 12,
   "n": 39,
   "trainN": 15,
   "testN": 24,
   "chosen": {
    "start": 3,
    "len": 6,
    "train": 15,
    "test": 21,
    "total": 36
   },
   "tied": [
    {
     "start": 3,
     "len": 6,
     "train": 15,
     "test": 21,
     "total": 36
    },
    {
     "start": 2,
     "len": 6,
     "train": 15,
     "test": 21,
     "total": 36
    },
    {
     "start": 3,
     "len": 7,
     "train": 15,
     "test": 21,
     "total": 36
    },
    {
     "start": 4,
     "len": 6,
     "train": 15,
     "test": 21,
     "total": 36
    },
    {
     "start": 2,
     "len": 7,
     "train": 15,
     "test": 21,
     "total": 36
    },
    {
     "start": 2,
     "len": 8,
     "train": 15,
     "test": 21,
     "total": 36
    }
   ],
   "oracle": 36
  }
 ],
 "seasonalTotal": 465,
 "holdout": 278,
 "holdoutN": 288,
 "train": 187,
 "trainN": 191,
 "oracle": 465,
 "pair": [
  {
   "label": "子",
   "next": 0,
   "prev": 0,
   "nextDir": 1,
   "prevDir": 1
  },
  {
   "label": "癸",
   "next": 1,
   "prev": 0,
   "nextDir": 1,
   "prevDir": 1
  },
  {
   "label": "丑",
   "next": 1,
   "prev": 1,
   "nextDir": 1,
   "prevDir": 1
  },
  {
   "label": "艮",
   "next": 2,
   "prev": 1,
   "nextDir": 1,
   "prevDir": 1
  },
  {
   "label": "寅",
   "next": 2,
   "prev": 2,
   "nextDir": 1,
   "prevDir": 1
  },
  {
   "label": "甲",
   "next": 3,
   "prev": 2,
   "nextDir": 1,
   "prevDir": 1
  },
  {
   "label": "卯",
   "next": 3,
   "prev": 3,
   "nextDir": 1,
   "prevDir": 1
  },
  {
   "label": "乙",
   "next": 4,
   "prev": 3,
   "nextDir": 1,
   "prevDir": 1
  },
  {
   "label": "辰",
   "next": 4,
   "prev": 4,
   "nextDir": 1,
   "prevDir": 1
  },
  {
   "label": "巽",
   "next": 5,
   "prev": 4,
   "nextDir": -1,
   "prevDir": 1
  },
  {
   "label": "巳",
   "next": 5,
   "prev": 5,
   "nextDir": -1,
   "prevDir": -1
  },
  {
   "label": "丙",
   "next": 6,
   "prev": 5,
   "nextDir": -1,
   "prevDir": -1
  },
  {
   "label": "午",
   "next": 6,
   "prev": 6,
   "nextDir": -1,
   "prevDir": -1
  },
  {
   "label": "丁",
   "next": 7,
   "prev": 6,
   "nextDir": -1,
   "prevDir": -1
  },
  {
   "label": "未",
   "next": 7,
   "prev": 7,
   "nextDir": -1,
   "prevDir": -1
  },
  {
   "label": "坤",
   "next": 8,
   "prev": 7,
   "nextDir": -1,
   "prevDir": -1
  },
  {
   "label": "申",
   "next": 8,
   "prev": 8,
   "nextDir": -1,
   "prevDir": -1
  },
  {
   "label": "庚",
   "next": 9,
   "prev": 8,
   "nextDir": -1,
   "prevDir": -1
  },
  {
   "label": "酉",
   "next": 9,
   "prev": 9,
   "nextDir": -1,
   "prevDir": -1
  },
  {
   "label": "辛",
   "next": 10,
   "prev": 9,
   "nextDir": -1,
   "prevDir": -1
  },
  {
   "label": "戌",
   "next": 10,
   "prev": 10,
   "nextDir": -1,
   "prevDir": -1
  },
  {
   "label": "乾",
   "next": 11,
   "prev": 10,
   "nextDir": 1,
   "prevDir": -1
  },
  {
   "label": "亥",
   "next": 11,
   "prev": 11,
   "nextDir": 1,
   "prevDir": 1
  },
  {
   "label": "壬",
   "next": 0,
   "prev": 11,
   "nextDir": 1,
   "prevDir": 1
  }
 ],
 "errors": [
  {
   "month": 5,
   "stem": "甲",
   "time": "艮",
   "source": "天乙",
   "model": "天空"
  },
  {
   "month": 5,
   "stem": "甲",
   "time": "乾",
   "source": "天乙",
   "model": "天空"
  },
  {
   "month": 5,
   "stem": "乙",
   "time": "艮",
   "source": "天后",
   "model": "青龙"
  },
  {
   "month": 5,
   "stem": "乙",
   "time": "乾",
   "source": "天后",
   "model": "白虎"
  },
  {
   "month": 5,
   "stem": "丙",
   "time": "艮",
   "source": "太阴",
   "model": "勾陈"
  },
  {
   "month": 5,
   "stem": "丙",
   "time": "乾",
   "source": "太阴",
   "model": "太常"
  },
  {
   "month": 5,
   "stem": "丁",
   "time": "艮",
   "source": "勾陈",
   "model": "太阴"
  },
  {
   "month": 5,
   "stem": "丁",
   "time": "乾",
   "source": "太常",
   "model": "太阴"
  },
  {
   "month": 5,
   "stem": "戊",
   "time": "艮",
   "source": "天空",
   "model": "天乙"
  },
  {
   "month": 5,
   "stem": "庚",
   "time": "艮",
   "source": "天空",
   "model": "天乙"
  },
  {
   "month": 5,
   "stem": "戊",
   "time": "乾",
   "source": "天空",
   "model": "天乙"
  },
  {
   "month": 5,
   "stem": "庚",
   "time": "乾",
   "source": "天空",
   "model": "天乙"
  },
  {
   "month": 5,
   "stem": "己",
   "time": "艮",
   "source": "青龙",
   "model": "天后"
  },
  {
   "month": 5,
   "stem": "己",
   "time": "乾",
   "source": "白虎",
   "model": "天后"
  },
  {
   "month": 5,
   "stem": "辛",
   "time": "艮",
   "source": "白虎",
   "model": "螣蛇"
  },
  {
   "month": 5,
   "stem": "辛",
   "time": "乾",
   "source": "白虎",
   "model": "天后"
  },
  {
   "month": 5,
   "stem": "壬",
   "time": "艮",
   "source": "太常",
   "model": "朱雀"
  },
  {
   "month": 5,
   "stem": "壬",
   "time": "乾",
   "source": "太常",
   "model": "太阴"
  },
  {
   "month": 5,
   "stem": "癸",
   "time": "艮",
   "source": "朱雀",
   "model": "太常"
  },
  {
   "month": 5,
   "stem": "癸",
   "time": "乾",
   "source": "太阴",
   "model": "太常"
  },
  {
   "month": 9,
   "stem": "甲",
   "time": "辛",
   "source": "太阴",
   "model": "太常"
  },
  {
   "month": 9,
   "stem": "乙",
   "time": "辛",
   "source": "玄武",
   "model": "白虎"
  },
  {
   "month": 9,
   "stem": "丙",
   "time": "辛",
   "source": "太常",
   "model": "天空"
  },
  {
   "month": 9,
   "stem": "丁",
   "time": "辛",
   "source": "天空",
   "model": "太常"
  },
  {
   "month": 9,
   "stem": "戊",
   "time": "辛",
   "source": "太常",
   "model": "太阴"
  },
  {
   "month": 9,
   "stem": "庚",
   "time": "辛",
   "source": "太常",
   "model": "太阴"
  },
  {
   "month": 9,
   "stem": "己",
   "time": "辛",
   "source": "白虎",
   "model": "玄武"
  },
  {
   "month": 9,
   "stem": "辛",
   "time": "辛",
   "source": "玄武",
   "model": "天后"
  },
  {
   "month": 9,
   "stem": "壬",
   "time": "辛",
   "source": "太阴",
   "model": "天乙"
  },
  {
   "month": 9,
   "stem": "癸",
   "time": "辛",
   "source": "天乙",
   "model": "太阴"
  },
  {
   "month": 10,
   "stem": "甲",
   "time": "甲",
   "source": "螣蛇",
   "model": "青龙"
  },
  {
   "month": 10,
   "stem": "乙",
   "time": "甲",
   "source": "朱雀",
   "model": "天空"
  },
  {
   "month": 10,
   "stem": "丙",
   "time": "甲",
   "source": "六合",
   "model": "白虎"
  },
  {
   "month": 10,
   "stem": "丁",
   "time": "甲",
   "source": "白虎",
   "model": "六合"
  },
  {
   "month": 10,
   "stem": "戊",
   "time": "甲",
   "source": "青龙",
   "model": "螣蛇"
  },
  {
   "month": 10,
   "stem": "庚",
   "time": "甲",
   "source": "青龙",
   "model": "螣蛇"
  },
  {
   "month": 10,
   "stem": "己",
   "time": "甲",
   "source": "天空",
   "model": "朱雀"
  },
  {
   "month": 10,
   "stem": "辛",
   "time": "甲",
   "source": "勾陈",
   "model": "天乙"
  },
  {
   "month": 10,
   "stem": "壬",
   "time": "甲",
   "source": "六合",
   "model": "天后"
  },
  {
   "month": 10,
   "stem": "癸",
   "time": "甲",
   "source": "天后",
   "model": "六合"
  },
  {
   "month": 11,
   "stem": "癸",
   "time": "坤",
   "source": "太阴",
   "model": "太常"
  },
  {
   "month": 12,
   "stem": "甲",
   "time": "辛",
   "source": "天后",
   "model": "白虎"
  },
  {
   "month": 12,
   "stem": "乙",
   "time": "辛",
   "source": "天乙",
   "model": "太常"
  },
  {
   "month": 12,
   "stem": "丙",
   "time": "辛",
   "source": "天后",
   "model": "玄武"
  },
  {
   "month": 12,
   "stem": "丁",
   "time": "辛",
   "source": "玄武",
   "model": "天后"
  },
  {
   "month": 12,
   "stem": "戊",
   "time": "辛",
   "source": "太常",
   "model": "天后"
  },
  {
   "month": 12,
   "stem": "庚",
   "time": "辛",
   "source": "太常",
   "model": "天后"
  },
  {
   "month": 12,
   "stem": "己",
   "time": "辛",
   "source": "白虎",
   "model": "天乙"
  },
  {
   "month": 12,
   "stem": "辛",
   "time": "辛",
   "source": "天空",
   "model": "太阴"
  },
  {
   "month": 12,
   "stem": "壬",
   "time": "辛",
   "source": "白虎",
   "model": "玄武"
  },
  {
   "month": 12,
   "stem": "癸",
   "time": "辛",
   "source": "玄武",
   "model": "白虎"
  }
 ]
}
```
E4不升格/E5 OPEN；原影、宋代24位完整方向律、季节真实昼夜、武备志异文、1059前独立D→H及其他旧缺口未闭；根状态/research-log此前读空未覆盖，状态日志增量合并此件；CLI/CI/P1–P8 NOT_RUN，main/master冻结。