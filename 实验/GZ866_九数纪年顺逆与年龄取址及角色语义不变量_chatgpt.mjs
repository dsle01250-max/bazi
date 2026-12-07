// GZ866 independent research; frozen input SHA 3b688eaaa80b429b5526bcca440f09b037911e0b
import {readFileSync} from 'node:fs';
function experiment(rows){
const wrap=n=>((n-1)%9+9)%9+1,mod=(n,m)=>((n%m)+m)%m;
const dir=["N","NE","E","SE","S","SW","W","NW"],colors=["white","black","blue","green","yellow","white","red","white","red"],elem=["metal","water","water","wood","earth","metal","fire","metal","fire"],mirror=[1,8,3,4,9,2,7,6];
const oldBy=new Map(rows.map(r=>[r.center,r])),data=[],phase=[],semantic=[];
for(let c=1;c<=9;c++){
const M=mirror.map(n=>wrap(n+c-5)),o=oldBy.get(c),R=o?o.ring:M.map((_,i)=>M[(i+4)%8]);
const role={center:c,mirrorLife:M[5],mirrorPower:M[1],ringLife:R[5],ringPower:R[1],inclusiveForward:wrap(c-3),inclusiveBackward:wrap(c+3),exclusiveForward:wrap(c-4),exclusiveBackward:wrap(c+4)};
data.push({c,M,R,ringObserved:!!o,oldRefMatch:o?M.every((n,i)=>n===o.ref[i]):null,role});
for(let i=0;i<8;i++)semantic.push({c,dir:dir[i],x:M[i],y:R[i],sameColor:colors[M[i]-1]===colors[R[i]-1],sameElement:elem[M[i]-1]===elem[R[i]-1]});
for(const [yearPolarity,s] of [["male",-1],["female",1]])for(let a=1;a<=9;a++){
const i=a===1?-1:mod(2+s*(a-2),8),j=i===-1?-1:mod(i+4,8),m=i===-1?c:M[i],r=i===-1?c:R[i],rot=j===-1?c:R[j];
phase.push({c,yearPolarity,agePhase:a,dir:i===-1?"C":dir[i],rotDir:j===-1?"C":dir[j],mirror:m,ringFixedEast:r,ringRotatedAnchor:rot,ringSignUndo:wrap(2*c-r),ringObserved:!!o});
}}
const count=(a,p)=>a.filter(p).length;
const stats={priorRef:count(data,x=>x.oldRefMatch===true),roleInclusive:count(data,x=>x.role.mirrorLife===x.role.inclusiveForward&&x.role.mirrorPower===x.role.inclusiveBackward),roleExclusive:count(data,x=>x.role.mirrorLife===x.role.exclusiveForward&&x.role.mirrorPower===x.role.exclusiveBackward),rawRoleSame:count(data,x=>x.role.mirrorLife===x.role.ringLife&&x.role.mirrorPower===x.role.ringPower),fixedEast:count(phase,x=>x.mirror===x.ringFixedEast),rotAnchor:count(phase,x=>x.mirror===x.ringRotatedAnchor),signUndo:count(phase,x=>x.mirror===x.ringSignUndo),observedFixedEast:count(phase,x=>x.ringObserved&&x.mirror===x.ringFixedEast),observedRotAnchor:count(phase,x=>x.ringObserved&&x.mirror===x.ringRotatedAnchor),color:count(semantic,x=>x.sameColor),element:count(semantic,x=>x.sameElement),distinctOrderedPairs:new Set(semantic.map(x=>`${x.x}:${x.y}`)).size};
const checks={frozenRef8:stats.priorRef===8,mirrorInclusive9:stats.roleInclusive===9,exclusive0:stats.roleExclusive===0,rawRole0:stats.rawRoleSame===0,phase162:phase.length===162,fixedEast18:stats.fixedEast===18,rot162:stats.rotAnchor===162,sign162:stats.signUndo===162,observed144:stats.observedRotAnchor===144,observed16:stats.observedFixedEast===16,semanticPairs72:stats.distinctOrderedPairs===72,color8:stats.color===8,element10:stats.element===10};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({stats,checks}));
return {scope:"Mirror base grid observed; shifted 8 grids conditional reuse. GZ865 eight rings observed electronic table; center5 ring extrapolated. Age path is Dorje glossary nine-phase candidate, not Mirror's ambiguous ten-leap footnote or historic 1863 sex-dependent starting value. Forward means descending chronological number; inclusive four = three steps.",data,phase,semantic,stats,checks}
}
const old=JSON.parse(readFileSync(new URL('../原始证据/GZ865_圆龟八层数环与九宫对径重编码实际输出_chatgpt.json',import.meta.url),'utf8'));
console.log(JSON.stringify(experiment(old.rows),null,2));
