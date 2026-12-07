// GZ855 exact V8 function, Node replay
import fs from 'node:fs';
function experiment(old){
 const E="木火土金水",B="子丑寅卯辰巳午未申酉戌亥",C=["青","赤","黄","白","黑"],N=[3,2,5,4,1],mod=(x,n)=>(x%n+n)%n;
 const role=[[4],[],[2],[0],[3],[2],[],[0,1],[],[3],[4],[1]],scale=[.5,null,null,2,null,null,null,2,null,null,.5,null];
 const rows=old.rows.map(x=>{const e=E.indexOf(x.element),k=x.k,targets=role[k].map(d=>mod(e+d,5));return {...x,offsets:role[k],colors:targets.map(t=>C[t]),factor:scale[k],originalBase:scale[k]===null?null:N[e]*scale[k],colorBase:scale[k]===null?[]:targets.map(t=>N[t]*scale[k])}});
 const groups=Object.entries(Object.groupBy(Array.from({length:12},(_,k)=>k),k=>old.weights[k])).map(([p,ks])=>({p,ks,conflict:ks.some(i=>ks.some(j=>i!==j&&role[i].length&&role[j].length&&!role[i].some(x=>role[j].includes(x))))}));
 const reverse=[0,1].map(wang=>Array.from({length:5},(_,d)=>({d,ks:role.flatMap((ds,k)=>(k===7?[wang]:ds).includes(d)?[k]:[])})).map(x=>({...x,weights:[...new Set(x.ks.map(k=>old.weights[k]))]})));
 const anchors=[{id:"waterForward",birth:8,sign:1},{id:"fireForward",birth:2,sign:1},{id:"fireYinReverse",birth:9,sign:-1},{id:"bodySiForwardHypothesis",birth:5,sign:1}];
 const soil=anchors.map(a=>({...a,rows:[...B].map((b,i)=>{const k=mod(a.sign*(i-a.birth)+3,12);return {b,k,p:old.weights[k],role:role[k],factor:scale[k]}})}));
 const diffs=soil.slice(1).map(s=>({id:s.id,stage:s.rows.filter((x,i)=>x.k!==soil[0].rows[i].k).length,peb:s.rows.filter((x,i)=>x.p!==soil[0].rows[i].p).length,knownBoth:s.rows.filter((x,i)=>x.role.length&&soil[0].rows[i].role.length).length,disjointRole:s.rows.filter((x,i)=>x.role.length&&soil[0].rows[i].role.length&&!x.role.some(d=>soil[0].rows[i].role.includes(d))).length,factorBoth:s.rows.filter((x,i)=>x.factor!==null&&soil[0].rows[i].factor!==null).length,factorDifferent:s.rows.filter((x,i)=>x.factor!==null&&soil[0].rows[i].factor!==null&&x.factor!==soil[0].rows[i].factor).length}));
 const both=rows.filter(x=>x.factor!==null),baseDifference=both.filter(x=>x.colorBase.every(v=>v!==x.originalBase)).length,basePossibleDifference=both.filter(x=>x.colorBase.some(v=>v!==x.originalBase)).length;
 const checks={reuse:old.checks.table60&&old.checks.correction,known:rows.filter(x=>x.colors.length).length===45,ambiguous:rows.filter(x=>x.colors.length===2).length===5,numeric:both.length===20,forwardObstruction:groups.filter(x=>x.conflict).length===3,reverseObstruction:reverse.every(v=>v.filter(x=>x.weights.length>1).length===4),baseCertain:baseDifference===10,basePossible:basePossibleDifference===15,water:soil[0].rows.every((x,i)=>x.k===old.rows.find(y=>y.element==="土"&&y.branch===B[i]).k),fireShift:diffs[0].stage===12&&soil[1].rows.every((x,i)=>x.k===mod(soil[0].rows[i].k+6,12))};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,groups,reverse,diffs}));
 return {scope:"Conditional partial color-role and numeric factors compared to frozen Tibetan stage weights. Unspecified stages remain null; imperial prosperity has two readings, each separately tested. Numeric base order not established. Body-Si full ring and Tibetan weights on Chinese alternative anchors are counterfactual.",role,scale,rows,groups,reverse,soil,diffs,baseDifference,basePossibleDifference,checks};
}
const old=JSON.parse(fs.readFileSync('原始证据/GZ854_藏汉十二生死所同锚与土体用及载体门控实际输出_chatgpt.json','utf8'));
console.log(JSON.stringify(experiment(old),null,2));
