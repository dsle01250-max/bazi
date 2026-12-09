function experiment(){
 const mod=x=>(x%12+12)%12,checks=[],check=(n,v)=>{if(!v)throw Error(n);checks.push(n)};
 const rel=(s,p)=>{let d=mod(p-s);return d===0?"守":d===6?"冲":d===4||d===8?"钓":d===1?"邻前":d===11?"邻后":"其他"};
 const byB=[],joint=new Map(),solo=new Map();let all=0,eqRel=0,eqNamed=0,wrongOrigin=0,wrongRole=0;
 for(let B=0;B<12;B++){
  let n=0,hit=0,named=0,trans={};for(let M=0;M<12;M++)for(let Y=0;Y<12;Y++){
   const u=mod(M-Y),v=mod(M+B-Y),a=mod(Y-B);
   if(mod(M-a)!==v||mod(M+B-Y)!==v)throw Error("coordinate bridge");
   if(mod(M+B-v)!==mod(M-u))throw Error("shifted frame");
   wrongOrigin+=Number(u!==v);wrongRole+=Number(mod(M+B-v)!==mod(M-v));
   let key=[Y,u,v].join(),key1=[Y,v].join();joint.set(key,(joint.get(key)||0)+1);solo.set(key1,(solo.get(key1)||0)+1);
   for(let P=0;P<12;P++){let R=rel(u,P),S=rel(v,P);if(rel(mod(u+B),mod(P+B))!==R)throw Error("covariance");n++;hit+=Number(R===S);named+=Number(R===S&&R!=="其他");const k=R+"→"+S;trans[k]=(trans[k]||0)+1;}
  }byB.push({B,n,hit,named,trans});all+=n;eqRel+=hit;eqNamed+=named;
 }
 check("age translation and palace translation",all===20736);
 check("only natal zi same absolute output",wrongOrigin===1584);
 check("palace anchor shift changes static role",wrongRole===1584);
 check("joint observations recover birth branch and Ming",joint.size===1728&&[...joint.values()].every(v=>v===1));
 check("single limit has 12 preimages",solo.size===144&&[...solo.values()].every(v=>v===12));
 check("joint role categories 44/144",eqRel===6336);
 check("named category matches 8/144",eqNamed===1152);
 check("zero offset all categories equal",byB[0].hit===1728);
 const sample={M:1,B:11,Y:0,u:mod(1-0),v:mod(1+11-0),relativeYear:mod(0-11)};
 check("亥生丑命子岁",sample.v===0&&sample.u===1&&sample.relativeYear===1);
 let gate=[];for(let B=0;B<12;B++)for(let g=0;g<2;g++)gate.push({B,g,offset:mod(B+g)});
 check("unknown birthday bit ambiguous offset",new Set(gate.map(x=>x.offset)).size===12&&gate.every(x=>gate.filter(y=>y.offset===x.offset).length===2));
 return {scope:"Formal same-year-label and same birthday gate. u=M−Y, v=M+B−Y. Relation categories include 守冲钓 (native examples) and immediate branch neighbors (宫前后, not full astrological evaluation); mutually exclusive coarse proxy, no angles, no personal predictions. No new ephemeris.",byB,all,eqRel,eqNamed,wrongOrigin,wrongRole,jointKeys:joint.size,soloKeys:solo.size,sample,gate,checks};
}
console.log(JSON.stringify(experiment(),null,2));
