// IR117. Xu's electronic text NA06403 ll.359-366; supplementary ll.370-386.
// Luo Jing Jie Ding vol.1 p.42 images: noon "從財", not a correction of Xu.
// Input role is read from text, NOT inferred from the target label.
const E='木火土金水',M='子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬';
const groups={木:'卯巽寅甲乙',火:'巳丙丁午',土:'丑艮未坤辰戌',金:'庚酉辛申乾',水:'亥壬子癸'};
const target={木:'甲癸亥艮',火:'丙丁乙酉',土:'戌庚丑未',金:'乾坤卯午',水:'子寅辰巽辛巳申壬'};
const roleGroups={本:'壬子丑甲丙丁未乾戌',子:'亥癸乙坤申辛',父:'寅巽',母:'庚',官:'艮卯巳午酉',财:'辰'};
const lookup=(g,m)=>Object.keys(g).find(k=>g[k].includes(m));
const mod=(n,m)=>(n%m+m)%m,shift=(e,k)=>E[mod(E.indexOf(e)+k,5)];
const roleOffset={本:0,子:1,父:-1,母:-1,官:3,财:2};
const staticOf=m=>lookup(groups,m),actual=m=>lookup(target,m),role=m=>lookup(roleGroups,m);
const rows=[...M].map(m=>({m,input:staticOf(m),observed:actual(m),role:role(m),canonical:shift(staticOf(m),roleOffset[role(m)]),jieDingVariant:m==='午'?shift(staticOf(m),roleOffset.财):shift(staticOf(m),roleOffset[role(m)])}));
function bound(key){const g={};for(const r of rows){const k=key(r);const v=g[k]??={};v[r.observed]=(v[r.observed]||0)+1;}return {keys:Object.keys(g).length,maximum:Object.values(g).reduce((t,v)=>t+Math.max(...Object.values(v)),0),groups:g};}
const counts=g=>Object.fromEntries([...E].map(e=>[e,g[e].length]));
// The supplementary explanation gives four distinct partial selectors.
// Do not extrapolate to the remaining eight mountains.
const B='子丑寅卯辰巳午未申酉戌亥',birth={甲:'亥',乙:'午',丙:'寅',丁:'酉',庚:'巳',辛:'子',壬:'申',癸:'卯'};
const yang=[...'甲丙庚壬'],yin=[...'乙丁辛癸'];
const tomb=m=>B[mod(B.indexOf(birth[m])+(yang.includes(m)?8:-8),12)];
const tombType={丑:'金',未:'木',戌:'火',辰:'水'};
const partial=[];
for(const m of '丑辰未戌')partial.push({m,rule:'four storage sites',condition:tombType[m],prediction:tombType[m]==='水'?'水':staticOf(m)});
for(const m of yin){
 const mate=yang.find(x=>tomb(x)===tomb(m)),a=staticOf(m),b=staticOf(mate);
 partial.push({m,rule:'same tomb pair; generating relation only',mate,tomb:tomb(m),prediction:shift(a,1)===b?b:a});
}
for(const m of yang){
 const a=staticOf(m),host=staticOf(birth[m]);partial.push({m,rule:'birth host supports or controls',host,at:birth[m],prediction:shift(host,2)===a?shift(a,-1):a});
}
for(const m of '寅申巳亥')partial.push({m,rule:'four birth sites under water; excess water becomes child',prediction:staticOf(m)==='水'?shift('水',1):'水'});
for(const r of partial){r.observed=actual(r.m);r.match=r.prediction===r.observed;}
// Explicit fire-facing example from Xu l.366, separate from transformation mnemonic.
const positive='甲癸亥艮子寅辰巽辛巳申壬';
const inward=(a,b)=>shift(b,1)===a||shift(b,2)===a;
const outward=(a,b)=>shift(a,1)===b||shift(a,2)===b;
const pred={
 xuanIn:m=>inward('火',actual(m)),
 staticIn:m=>inward('火',staticOf(m)),
 xuanOut:m=>outward('火',actual(m)),
 symmetric:m=>inward('火',actual(m))||outward('火',actual(m)),
 canonicalRoleIn:m=>inward('火',rows.find(r=>r.m===m).canonical)
};
const downstream=Object.fromEntries(Object.entries(pred).map(([k,f])=>{const a=[...M].map(m=>({m,observed:positive.includes(m),predicted:f(m)}));return [k,{match:a.filter(r=>r.observed===r.predicted).length,falsePositive:a.filter(r=>!r.observed&&r.predicted).map(r=>r.m),falseNegative:a.filter(r=>r.observed&&!r.predicted).map(r=>r.m),positive:a.filter(r=>r.predicted).map(r=>r.m)}]}));
const out={scope:'text reconstruction, same-work explanations are not independent prediction; Jie Ding printed variant is a separate work',rows,staticCounts:counts(groups),targetCounts:counts(target),roleCounts:Object.fromEntries(Object.entries(roleGroups).map(([k,v])=>[k,v.length])),canonical:rows.filter(r=>r.canonical===r.observed).length,crossWorkVariant:rows.filter(r=>r.jieDingVariant===r.observed).length,errors:rows.filter(r=>r.canonical!==r.observed),bounds:{fixedElementWater:bound(r=>r.input+'水'),elementAndNeighbors:bound(r=>{const i=M.indexOf(r.m);return [staticOf(M[mod(i-1,24)]),r.input,staticOf(M[(i+1)%24])].join('')})},partial:{rows:partial,match:partial.filter(r=>r.match).length,uncovered:[...M].filter(m=>!partial.some(r=>r.m===m))},downstream};
if(rows.length!==24||rows.some(r=>!r.input||!r.role||!r.observed)||out.canonical!==23||out.crossWorkVariant!==24||partial.length!==16||out.partial.match!==16||out.downstream.xuanIn.match!==24||out.downstream.staticIn.match!==17)throw Error('regression');
console.log(JSON.stringify(out,null,2));
