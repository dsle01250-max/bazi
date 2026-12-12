// IR114: source-defined six qi groups, static dragon elements, conditional modern angular axes.
// No historical ephemeris or compass measurement asserted.
const mod=(x,m)=>(x%m+m)%m;
const mountains=[...'子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬'];
const terms=[...''].concat(['冬至','小寒','大寒','立春','雨水','惊蛰','春分','清明','谷雨','立夏','小满','芒种','夏至','小暑','大暑','立秋','处暑','白露','秋分','寒露','霜降','立冬','小雪','大雪']);
const groups=['丑艮寅甲','卯乙辰巽','巳丙午丁','未坤申庚','酉辛戌乾','亥壬子癸'];
const rawFourth='坤未申庚'; // source order retained; normalize as group membership only
const qi=['厥阴','少阴','少阳','太阴','阳明','太阳'], qel=['木','火','火','土','金','水'];
const stat={木:'卯巽寅甲乙',火:'巳丙丁午',土:'丑艮未坤辰戌',金:'庚酉辛申乾',水:'亥壬子癸'};
const staticOf=m=>Object.keys(stat).find(k=>stat[k].includes(m));
const G=m=>groups.findIndex(g=>g.includes(m));
const rows=mountains.map((m,i)=>({mountain:m,ordinal:i,azimuthCenter:i*15,term:terms[i],lambda:mod(270+i*15,360),qi:qi[G(m)],staticElement:staticOf(m),temporalElement:qel[G(m)],equal:staticOf(m)===qel[G(m)]}));
const groupSummary=groups.map((g,i)=>({qi:qi[i],element:qel[i],mountains:g,static:[...g].map(m=>staticOf(m)),matches:[...g].filter(m=>staticOf(m)===qel[i]).length}));
const rotations=[];
for(const direction of [1,-1])for(let shift=0;shift<24;shift++){
 const n=rows.filter((r,i)=>r.staticElement===rows[mod(direction*i+shift,24)].temporalElement).length;
 rotations.push({direction,shift,n});
}
const elem=['木','火','土','金','水'];
const hist=(a,f)=>Object.fromEntries(elem.map(e=>[e,a.filter(r=>f(r)===e).length]));
const staticCounts=hist(rows,r=>r.staticElement), temporalCounts=hist(rows,r=>r.temporalElement);
const upper=elem.reduce((t,e)=>t+Math.min(staticCounts[e],temporalCounts[e]),0);
// Same modern angular input, separate annual start roles: li chun 315, da han 300.
const host=['木','火','金','水'];
const grid=Array.from({length:360},(_,k)=>{
 const lon=k+.5,s=mod(lon-315,360),j=Math.floor(s/90),z=s%90;
 const a=z<72?host[j]:'土',q=Math.floor(mod(lon-300,360)/60),b=qel[q];
 return {k,host:a,qi:qi[q],qiElement:b,equal:a===b};
});
const matrix=Object.fromEntries(elem.map(a=>[a,Object.fromEntries(qi.map(b=>[b,grid.filter(r=>r.host===a&&r.qi===b).length]))]));
const segments=[];for(const r of grid){const p=segments.at(-1);if(p&&p.host===r.host&&p.qi===r.qi)p.end=r.k+1;else segments.push({start:r.k,end:r.k+1,host:r.host,qi:r.qi,qiElement:r.qiElement,equal:r.equal});}
const out={scope:'Two electronic transcriptions, normalized group membership; common modern solar longitude, no ancient physical date or forecast',rawFourth,rows,groupSummary,staticCounts,temporalCounts,matching24:rows.filter(r=>r.equal).length,rotations,arbitraryPermutationUpperBound:upper,angular:{hostAnchor:315,qiAnchor:300,matches:grid.filter(r=>r.equal).length,matrix,segments,hostCounts:hist(grid,r=>r.host),qiCounts:hist(grid,r=>r.qiElement)}};
if(out.matching24!==15||out.angular.matches!==216||upper!==20||new Set(mountains).size!==24||groups.join('').length!==24)throw Error('regression');
console.log(JSON.stringify(out,null,2));
