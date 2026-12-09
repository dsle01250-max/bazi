import {readFileSync} from 'node:fs';
function run(old){
const g="坤震坎兑艮离巽乾",names=["祸害","绝命","生气","天医","绝体","游魂","福德","五鬼","鬼吏","养者"];
const raw=[["离","艮乾震兑坎坤巽艮坎坤",[1,8,16,24,32,40,41,48,56,64],[70]],["坤","震坎艮巽乾离兑震震离",[2,9,17,25,33,42,49,57,65,73],[8]],["乾","巽离兑震坤坎艮巽离坎",[4,11,19,27,35,44,51,59,67,75],[]],["坎","兑坤巽艮离乾震兑坤乾",[5,12,20,28,36,45,52,60,68,76],[8]]];
const norm=s=>s.replace(/離/g,"离").replace(/兌/g,"兑");
const expected=[1,2,4,6,7,5,3,1,null,5];
const classicalSmall={生气:4,天医:6,绝体:7,游魂:5,五鬼:1,福德:3,绝命:2};
const classicalLarge={生气:4,天医:3,祸害:1,绝命:2,五鬼:6};
const rows=raw.flatMap(([q,s])=>names.map((role,i)=>({q,role,dest:s[i],mask:g.indexOf(q)^g.indexOf(s[i]),expected:expected[i]})));
const ages=raw.flatMap(([q,s,ns])=>ns.map(n=>({q,n,gated:norm(old.age[n-1].m),naive:"离坤兑乾坎艮震巽"[(n-1)%8]})));
const uncertain=raw.flatMap(([q,s,ns,us])=>us.map(n=>({q,n,gated:norm(old.age[n-1].m),note:"尾段疑截断，不作完整年龄计数；按裸读均不合"})));
const byRole=Object.fromEntries(names.map(r=>[r,[...new Set(rows.filter(x=>x.role===r).map(x=>x.mask))]]));
const primary=rows.filter(x=>names.indexOf(x.role)<7);
const stats={ageN:ages.length,gated:ages.filter(x=>x.q===x.gated).length,naive:ages.filter(x=>x.q===x.naive).length,primaryN:primary.length,primaryHit:primary.filter(x=>x.mask===x.expected).length,smallHit:rows.filter(x=>Object.hasOwn(classicalSmall,x.role)&&x.mask===classicalSmall[x.role]).length,smallN:rows.filter(x=>Object.hasOwn(classicalSmall,x.role)).length,largeHit:rows.filter(x=>Object.hasOwn(classicalLarge,x.role)&&x.mask===classicalLarge[x.role]).length,largeN:rows.filter(x=>Object.hasOwn(classicalLarge,x.role)).length};
const tests={primary:stats.primaryHit===28,complete:raw.every(([q,s])=>new Set(Array.from(s.slice(0,7),v=>g.indexOf(q)^g.indexOf(v))).size===7),age:stats.gated===40,naive:stats.naive<stats.gated,small:stats.smallHit===28,large:stats.largeHit===12,duplicate:rows.filter(x=>x.role==="五鬼").every(x=>x.mask===1),nurse:rows.filter(x=>x.role==="养者").every(x=>x.mask===5),clerk:byRole["鬼吏"].join()==="7,1,2",aliases:raw.every(([q,s])=>new Set(s).size===7),uncertain:uncertain.length===3};
for(const [k,v] of Object.entries(tests))if(!v)throw Error(k);return {rows,ages,uncertain,byRole,stats,tests};
}
const old=JSON.parse(readFileSync(new URL('../原始证据/GZ777_五行大义游年十数门控与六甲年立及三爻转换实际输出_chatgpt.json',import.meta.url),'utf8'));
console.log(JSON.stringify(run(old),null,2));
