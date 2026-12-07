// GZ863 independent research. Replay from repository root with node.
import fs from 'node:fs';
function experiment(old){
 const raw=["离坎 乾坤 兑艮 震巽","离震 坎巽 兑乾 艮坤","巽离 坤兑 乾坎 艮震","兑兑 离离 乾乾 艮艮","坎坤 坎坎 震震 巽巽","离艮 巽乾 兑坎 震坤","兑离 坤巽 乾震 艮坎","离乾 兑震 坤坎 艮巽","乾坎 离坤 巽兑 震艮"],masks=[7,4,3,0,0,1,6,2,5],key=s=>[...s].sort().join(""),names=Object.keys(old.B),all=names.flatMap((a,i)=>names.slice(i).map(b=>key(a+b))),hi=new Set([3,5,7,4]);
 const row=(p,i)=>({p,key:key(p),rank:i+1,mask:old.B[p[0]]^old.B[p[1]],match:(old.B[p[0]]^old.B[p[1]])===masks[i]});
 const cells=raw.flatMap((s,i)=>s.split(" ").map(p=>row(p,i))),group=a=>{const g={};for(const x of a)(g[x.key]??=[]).push(x.rank);return g},g=group(cells),dups=Object.entries(g).filter(([_,v])=>v.length>1),missing=all.filter(k=>!g[k]);
 const edits=[{rank:3,from:"乾坎",to:"乾艮"},{rank:3,from:"艮震",to:"坎震"},{rank:5,from:"坎坤",to:"坤坤"}],corrected=cells.map(x=>{const e=edits.find(e=>e.rank===x.rank&&e.from===x.p);return e?row(e.to,x.rank-1):x}),cg=group(corrected);
 const classify=(a,b)=>{let mask=old.B[a]^old.B[b];return mask===0?(hi.has(old.B[a])?4:5):masks.indexOf(mask)+1};
 const model=all.map(k=>({key:k,rank:classify(k[0],k[1])})),ordered=names.flatMap(a=>names.map(b=>({a,b,rank:classify(a,b)}))),rankCount=Array.from({length:9},(_,i)=>ordered.filter(x=>x.rank===i+1).length);
 const affine=Array.from({length:16},(_,k)=>({k,hits:names.filter(a=>{let x=old.B[a]&(k%8);let y=(x^(x>>1)^(x>>2))&1;return Boolean(y^(k>>3))===hi.has(old.B[a])}).length}));const best=Math.max(...affine.map(x=>x.hits));
 const oldRank=[1,2,3,4,6,7,8,9],dict=old.dict.map(x=>({p:x.p,label:x.c,rank:x.rank===0?5:oldRank[x.rank-1],model:classify(x.p[0],x.p[1])}));const overlapRaw=old.dict.filter(x=>cells.some(c=>c.key===key(x.p)&&c.rank===(x.rank===0?5:oldRank[x.rank-1]))).length;
 const checks={reuse63:old.cells.length===63&&old.cells.every(x=>x.match),raw36:cells.length===36&&Object.keys(g).length===33,threeDuplicates:dups.length===3&&missing.length===3,rawMask33:cells.filter(x=>x.match).length===33,conditionalCover:corrected.every(x=>x.match)&&Object.keys(cg).length===36&&Object.values(cg).every(v=>v.length===1),conditionalModel:model.every(x=>cg[x.key][0]===x.rank),rankSizes:rankCount.join()==="8,8,8,4,4,8,8,8,8",dict28:dict.filter(x=>x.rank===x.model).length===28,rawOverlap27:overlapRaw===27,affineFails:best===6,diagonalGate:classify("乾","乾")===4&&classify("坎","坎")===5&&classify("坤","坤")===5};
 if(Object.values(checks).some(x=>!x))throw Error(JSON.stringify(checks));
 return {scope:"Cornu Table16 electronic extraction literal vs explicit conditional corrections; not a verified print erratum. Dorje-derived dictionary GZ862 frozen, not independent original. Diagonal split is a competing model, not proved original universal rule.",raw,cells,dups,missing,edits,corrected,model,ordered,rankCount,affine,best,dict,overlapRaw,checks};
}
console.log(JSON.stringify(experiment(JSON.parse(fs.readFileSync('原始证据/GZ862_藏汉八卦变爻同构与九类关系冲突实际输出_chatgpt.json','utf8'))),null,2));
