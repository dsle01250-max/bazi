import {readFileSync} from 'node:fs';
function run(soil,rod,medical,old){
 const G="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",mod=(x,n)=>((x%n)+n)%n;
 const raw=[[8,"立春","艮","戊寅 己丑"],[3,"春分","震","乙卯"],[4,"立夏","巽","戊辰 己巳"],[9,"夏至","离","丙午"],[2,"立秋","坤","己未 戊申"],[7,"秋分","兑","辛酉"],[6,"立冬","乾","戊戌 己亥"],[1,"冬至","坎","壬子"]];
 const stars=["天蓬水","天芮土","天冲木","天辅木","天禽土","天心金","天柱金","天任土","天英火"].map((v,i)=>({p:i+1,star:v.slice(0,2),element:v[2]}));
 const outer=raw.flatMap(([p,season,gua,a])=>a.split(" ").map(pillar=>({p,season,gua,pillar,stem:pillar[0],branch:pillar[1],corner:p%2===0,starElement:stars[p-1].element})));
 const rows=Array.from({length:60},(_,n)=>{const stem=G[n%10],branch=B[n%12],pillar=stem+branch,o=outer.find(x=>x.pillar===pillar);return {n,pillar,stem,branch,outer:o?.p??null,corner:o?.corner??false,centralStem:stem==="戊"||stem==="己",starElement:o?.starElement??null,roles:[...(o?[o.p]:[]),...(stem==="戊"||stem==="己"?[5]:[])]}});
 const h={};for(const r of rows){const k=r.roles.length===0?"none":r.roles.length===2?"both":r.roles[0]===5?"centerOnly":"outerOnly";h[k]=(h[k]||0)+1}
 const branchOnly=rows.filter(r=>outer.some(o=>o.branch===r.branch)).length;
 // Read prior GZ330 寅月 stem; compare a single 五虎 or 五鼠-like linear 12-branch row, not a civil year chart.
 const month=old.tiger.map(t=>{const start=G.indexOf(t.t),pred=outer.map(o=>G[mod(start+mod(B.indexOf(o.branch)-2,12),10)]+o.branch);return {yearStem:t.s,start:t.t,match:pred.filter((v,i)=>v===outer[i].pillar).length,pred}});
 const hour=[0,2,4,6,8].map(start=>{const pred=outer.map(o=>G[mod(start+B.indexOf(o.branch),10)]+o.branch);return {start:G[start],match:pred.filter((v,i)=>v===outer[i].pillar).length,pred}});
 const starSoil=stars.filter(s=>s.element==="土").map(s=>s.p),corners=raw.filter(x=>x[0]%2===0).map(x=>x[0]);
 const spatial={cornerSoilOverlap:corners.filter(p=>starSoil.includes(p)),starSoil,cornerP:corners,sourceDisaster:medical.disaster.filter(r=>stars[r.source-1].element===r.element).length};
 const sums={luoCardinal:[1,3,7,9].reduce((s,p)=>s+p,0),luoCorner:corners.reduce((s,p)=>s+p,0),luoCenter:5,rodYang:rod.male.reduce((s,g)=>s+rod.counts[g],0),rodYin:rod.female.reduce((s,g)=>s+rod.counts[g],0),rodCenter:9};
 const double={luo:[sums.luoCardinal*2,sums.luoCorner*2,sums.luoCenter*2],rod:[sums.rodYang*2,sums.rodYin*2,sums.rodCenter*2],starSoil:2*starSoil.reduce((s,p)=>s+p,0)};
 const assertions={source12:outer.length===12&&new Set(outer.map(o=>o.pillar)).size===12&&new Set(outer.map(o=>o.branch)).size===12,legal:outer.every(o=>rows.some(r=>r.pillar===o.pillar)),roles:h.both===8&&h.centerOnly===4&&h.outerOnly===4&&h.none===44,corner:rows.filter(r=>r.corner).every(r=>r.centralStem),cardinal:outer.filter(o=>!o.corner).every(o=>o.starElement===({1:"水",3:"木",7:"金",9:"火"})[o.p]),star:starSoil.join()==="2,5,8"&&spatial.cornerSoilOverlap.length===2&&spatial.sourceDisaster===30,monthly:Math.max(...month.map(x=>x.match))<12&&Math.max(...hour.map(x=>x.match))<12,counts:double.luo.join()==="40,40,10"&&double.rod.join()==="36,36,18"&&double.starSoil===30,reuse:soil.stemBounds.tailMin===2&&soil.stemBounds.tailMax===4&&branchOnly===60};
 return {scope:"Historical symbolic address comparison, not clinical advice. 12 named pillars transcribed from Zhang Leijing vol9; all Wu/Ji is separate central stem selector; central Taiyi-day clause not inferred from stems. 60 legal pillar labels, repeat six times only nominal 360 days. Month/hour models are frozen linear negative controls; Lo Shu weights vs rod weights separate hypotheses, not day durations.",raw,stars,outer,rows,h,branchOnly,month,hour,spatial,sums,double,priorSeasonStemBounds:soil.stemBounds,assertions};
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const out=run(...["../原始证据/GZ620_中气双九与季末土旺实际输出_chatgpt.json","../原始证据/GZ632_阴阳卦筹与秋土双九实际输出_chatgpt.json","../原始证据/GZ638_六元正纪五步与灾宫实际输出_chatgpt.json","../实验/历推GZ330_实际输出_chatgpt.json"].map(read));if(!Object.values(out.assertions).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out,null,2));
