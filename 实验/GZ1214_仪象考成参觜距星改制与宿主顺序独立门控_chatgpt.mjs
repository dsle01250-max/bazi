// GZ1214_仪象考成参觜距星改制与宿主顺序独立门控
console.log(JSON.stringify((function run(widths){
const groups=["角亢氐房心尾箕","斗牛女虚危室壁","奎娄胃昴毕觜参","井鬼柳星张翼轸"];
const role="木金土日月火水";const oldGroups=groups.map((g,i)=>i===2?"奎娄胃昴毕参觜":g);
const fixed=Object.fromEntries(groups.flatMap(g=>Array.from(g).map((s,i)=>[s,role[i]])));
const positions=groups.flatMap((g,q)=>Array.from(g).map((s,k)=>({q,k,newHost:s,oldHost:oldGroups[q][k],canonicalRole:role[k],oldNamedRole:fixed[oldGroups[q][k]],newNamedRole:fixed[s]})));
const namedDisagreement=positions.filter(r=>r.canonicalRole!==r.oldNamedRole);
const sourceGap=60,refNew=60,refOld=-60,Z=0,J=696;
const host=(x,edges)=>edges.filter(e=>e.x<=x).at(-1).name;
const oldEdges=[{x:-120,name:"毕"},{x:refOld,name:"参"},{x:Z,name:"觜"},{x:J,name:"井"}];
const newEdges=[{x:-120,name:"毕"},{x:Z,name:"觜"},{x:refNew,name:"参"},{x:J,name:"井"}];
const rows=[];for(let x=-120;x<J;x++){const old=host(x,oldEdges),now=host(x,newEdges),relabel=old==="参"?"觜":old==="觜"?"参":old;rows.push({x,old,now,relabel,oldRole:fixed[old],newRole:fixed[now],oldDegree:x-oldEdges.find(e=>e.name===old).x,newDegree:x-newEdges.find(e=>e.name===now).x})}
const changed=rows.filter(r=>r.old!==r.now),wrongRelabel=rows.filter(r=>r.relabel!==r.now),bothRef=rows.filter(r=>r.old==="参"&&r.now==="参");
const runs=[];for(const r of rows){const key=r.old+"→"+r.now;const last=runs.at(-1);if(last?.key===key)last.end=r.x+1;else runs.push({key,start:r.x,end:r.x+1})}
const gates=[];for(const node of [0,1])for(const ruler of [0,1])gates.push({node,ruler,rahuAscending:node===0,hostOrder:ruler===0?"参觜":"觜参",exampleRole:fixed[host(100,ruler===0?oldEdges:newEdges)]});
const checks={groups:positions.length===28,mismatch:namedDisagreement.length===2,canonical:positions.every(r=>r.canonicalRole===r.newNamedRole),count:rows.length===816,changed:changed.length===696,relabel:wrongRelabel.length===120,segments:runs.map(r=>r.key).join(",")==="毕→毕,参→毕,觜→觜,觜→参",noCommonShen:bothRef.length===0,roleShift:changed.every(r=>r.oldRole!==r.newRole),gates:gates.length===4,newGap:refNew-Z===sourceGap,oldAssets:widths.priorNodeOffset===82};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,runs,wrongRelabel:wrongRelabel.length}));
return {scope:"Primary electronic source gives approximately one degree for opposing ordering; 60 arcmin each side is a deliberately rounded local proxy (not historical measured exact). J=696 assumes new Shen width 636 arcmin per memorial. Bi origin -120 arbitrary guard. Physical coordinate held fixed, isolated reference move; not whole sky epoch change. Fixed named hosts from memorial, ordinal remapping separately. Gate combinations are logical, not all documented historical eras. Old Shoushi widths are references, not new tables.",widths,positions,namedDisagreement,oldEdges,newEdges,rows,runs,changed:changed.length,wrongRelabel:wrongRelabel.length,gates,checks}})({"yellow":[0.05,10.28],"red":[0.05,11.1],"P":365.2575,"priorNodeOffset":82}),null,2));
