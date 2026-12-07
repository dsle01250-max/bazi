// independent conditional GZ867; source transcription and J29 reuse
function experiment(){
const mod=(x,m)=>((x%m)+m)%m;
const names="Mindrug Narma Go Lag Nabso Gyal Kak Chu Dre Wo Mezhi Nag Sari Saga Lhatsam Nron Nrub Chuto Chume Drozhin Jizhin Mondrey Mondru Trumto Trummey Namdru Juggu Tranye".split(" ");
const cn="昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕 斗 女 牛 危 虚 室 壁 奎 娄 胃".split(" ");
const monthTriples=[[7,9,11],[13,15,17],[19,23,26],[0,2,5]],oldCN="昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃".split(" "),t1299="翼 角 氐 心 箕 女 室 娄 昴 觜 鬼 星".split(" ");
const elements=["木","火","金","水"],dirs=["东","南","西","北"],corners=["东南","西南","西北","东北"];
const rows=names.map((name,i)=>({i,name,cn:cn[i],dir:i%7===6?corners[Math.floor(i/7)]:dirs[Math.floor(i/7)],elem:i%7===6?"土":elements[Math.floor(i/7)],selected:monthTriples.flat().includes(i),t27:i<=19?i:i-1,oldCNindex:oldCN.indexOf(cn[i])}));
const months=monthTriples.flat().map((i,j)=>({month:j+1,i,name:names[i],cn:cn[i],t1299Month:mod(j-1,12)+1,expected:t1299[mod(j-1,12)],elem:rows[i].elem}));
const selected=rows.filter(r=>r.selected),gaps=(a,m)=>a.map((v,i)=>mod(a[(i+1)%a.length]-v,m)),s28=selected.map(r=>r.i),s27=selected.map(r=>r.t27);
const phase27=Array.from({length:108},(_,p)=>{const a=Array.from({length:12},(_,j)=>Math.floor(mod(p+9*j,108)/4)).sort((a,b)=>a-b);return {p,hit:a.filter(i=>s27.includes(i)).length}});
const phase28=Array.from({length:84},(_,p)=>{const a=Array.from({length:12},(_,j)=>Math.floor(mod(p+7*j,84)/3)).sort((a,b)=>a-b);return {p,hit:a.filter(i=>s28.includes(i)).length}});
const chineseDir=x=>["东","北","西","南"][Math.floor(mod(x-11,28)/7)];
const confusion=Object.fromEntries([...dirs,...corners].map(d=>[d,Object.fromEntries(dirs.map(q=>[q,rows.filter(r=>r.dir===d&&chineseDir(r.oldCNindex)===q).length]))]));
const literalGroups=monthTriples.map(a=>a.map(i=>rows[i].elem)),monthHits=months.filter(m=>m.cn===m.expected).length;
const stats={monthHits,sequenceHits:rows.filter(r=>r.i===r.oldCNindex).length,earthSelected:selected.filter(r=>r.elem==="土").length,elementCounts:Object.fromEntries([...elements,"土"].map(e=>[e,selected.filter(r=>r.elem===e).length])),gaps28:gaps(s28,28),gaps27:gaps(s27,27),max27:Math.max(...phase27.map(r=>r.hit)),max28:Math.max(...phase28.map(r=>r.hit)),annularCollision:rows.filter(r=>r.t27===19).map(r=>({name:r.name,dir:r.dir,elem:r.elem,selected:r.selected})),literalGroups,confusion};
const checks={n28:rows.length===28,n27:new Set(rows.map(r=>r.t27)).size===27,unique12:selected.length===12,month12:monthHits===12,seq24:stats.sequenceHits===24,soilOne:stats.earthSelected===1,collision:stats.annularCollision.length===2&&stats.annularCollision[0].elem!==stats.annularCollision[1].elem,negative27:stats.max27<12,negative28:stats.max28<12,threeTriplesCross:literalGroups.filter(a=>new Set(a).size>1).length===2};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({stats,checks}));return {scope:"Textual identity mapping not star identity or historic longitude; Tibetan 28→27 quotient merges Drozhin/Jizhin; uniform angular phase models conditional, floor only and no independently chosen boundary ties.",rows,months,phase27,phase28,stats,checks}
}
console.log(JSON.stringify(experiment(),null,2));
