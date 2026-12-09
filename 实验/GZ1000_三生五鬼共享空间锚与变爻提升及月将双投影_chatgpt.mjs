import {readFileSync} from 'node:fs';
function run(old,roles){
const z="子丑寅卯辰巳午未申酉戌亥",g="坤震坎兑艮离巽乾",seq=Array.from({length:12},(_,i)=>i),mod=x=>(x%12+12)%12;
// GZ845 fixed F, copied from source contract, not re-estimated from S.6164.
const f=[1,8,8,3,4,4,9,2,2,7,6,6],toG={1:2,8:4,3:1,4:6,9:5,2:0,7:3,6:7};
const q=f.map(n=>toG[n]),sizes=Array.from({length:8},(_,i)=>q.filter(x=>x===i).length);
const masks=Array.from({length:8},(_,k)=>({k,violations:sizes.map((n,i)=>({q:g[i],target:g[i^k],from:n,to:sizes[i^k]})).filter(x=>x.from!==x.to),roles:Object.entries(roles.byRole).filter(([r,ks])=>ks.length===1&&ks[0]===k).map(([r])=>r)})).map(x=>({...x,lifts:x.violations.length?0:16}));
const dihedral=[];for(let sign of [1,-1])for(let c of seq){let matches=masks.filter(k=>seq.every(b=>q[mod(sign*b+c)]===(q[b]^k.k))).map(x=>x.k);let joint=seq.map(b=>({b:z[b],j:z[mod(sign*b+c)],a:g[q[b]],other:g[q[mod(sign*b+c)]]}));dihedral.push({sign,c,matches,joint,distinct:new Set(joint.map(x=>x.a+x.other)).size});}
const good=dihedral.filter(x=>x.matches.length);
const refl=dihedral.filter(x=>x.sign===-1).map(x=>({c:x.c,distinct:x.distinct,descends:x.distinct===8}));
const liftByRole=Object.fromEntries(masks.flatMap(x=>x.roles.map(r=>[r,x.lifts])));
const tests={oldMap:old.branches.find(x=>x.step===0).map.every(([k,v])=>f.includes(k)&&v[0]===k)&&old.branches.find(x=>x.step===1).conflicts.every(x=>x.witness.every(y=>f[y.input]===x.fiber&&f[mod(y.input+1)]===y.out)),sizes:sizes.filter(x=>x===1).length===4&&sizes.filter(x=>x===2).length===4,north:f[0]===1&&g[q[0]]==="坎",refl:refl.every(x=>x.distinct===(x.c%3===0?8:12)),nominal:refl.find(x=>x.c===1).distinct===12,second:refl.find(x=>x.c===2).distinct===12,lift:masks.every(x=>x.lifts===(x.violations.length?0:16))&&masks.filter(x=>x.lifts>0).map(x=>x.k).join()==="0",joint:dihedral.every(x=>x.distinct===(x.c%3===0?8:12)),roles:Object.keys(liftByRole).length===9,center:!f.includes(5),dihedral:good.length===1&&good[0].sign===1&&good[0].c===0&&good[0].matches.join()==="0"};
for(let [k,v] of Object.entries(tests))if(!v)throw Error(k);
return {f,q,sizes,masks,dihedral,good,refl,liftByRole,tests};
}
const get=p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8'));
console.log(JSON.stringify(run(get("原始证据/GZ845_十二九宫共同商与八宫投影不可交换实际输出_chatgpt.json"),get("原始证据/GZ998_考命书游年年龄留出与八卦多角色掩码实际输出_chatgpt.json")),null,2));
