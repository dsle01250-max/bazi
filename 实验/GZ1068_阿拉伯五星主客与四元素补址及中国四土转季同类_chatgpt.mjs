import fs from 'node:fs';
const experiment=(terms)=>{
const B=["水","土","木","木","土","火","火","土","金","金","土","水"],D=["土","土","木","火","金","水","日","月","水","金","火","木"],E=["火","土","风","水"],M=["转季","固定","双体"],m=x=>(x%12+12)%12;
const rows=B.map((b,i)=>{let z=m(10-i);return {b:i,z,B:b,D:D[i],trip:E[z%4],mode:M[z%3]}});
const soil=rows.filter(x=>x.B==="土"),key=(...v)=>v.join("/");
const keys=new Set(rows.map(x=>key(x.B,x.trip))),modeKeys=new Set(rows.map(x=>key(x.B,x.mode)));
const get=(rr,fields,weighted=false)=>{const a=new Map;for(const v of terms){let row=rr.find(x=>x.z===v.z);if(!row)continue;let k=key(row.B,...fields.map(f=>v[f]));if(!a.has(k))a.set(k,new Map);let map=a.get(k);map.set(row.b,(map.get(row.b)||0)+(weighted?v.end-v.start:1))}let n=0,best=0,amb=0;for(const v of a.values()){n+=[...v.values()].reduce((a,b)=>a+b,0);best+=Math.max(...v.values());amb+=+(v.size>1)}return {keys:a.size,total:n,best,ambiguous:amb}};
const scores={allPair:get(rows,["p","g"]),soilPair:get(soil,["p","g"]),soilPairWeighted:get(soil,["p","g"],true),soilMain:get(soil,["p"]),soilGuest:get(soil,["g"]),soilMainPhase:get(soil,["p","j"])};
const checks=[keys.size===12,modeKeys.size===9,soil.every(x=>x.mode==="转季"),new Set(soil.map(x=>x.trip)).size===4,rows.every(x=>(x.B==="土")===(x.mode==="转季")),scores.soilPair.keys===25,scores.soilPair.ambiguous===25,scores.soilPair.best===25,scores.soilPair.total===100,scores.allPair.best===125,scores.allPair.total===300,scores.soilMainPhase.best===25,scores.soilPairWeighted.total===105000];if(checks.some(x=>!x))throw Error(JSON.stringify({scores,checks,modeKeys:modeKeys.size}));return {rows,soil,keys:keys.size,modeKeys:modeKeys.size,scores,checks};
};
const source=new URL("../原始证据/GZ1044_五曜界限主客与七曜时权递归移植及联合取址实际输出_chatgpt.json",import.meta.url);
console.log(JSON.stringify(experiment(JSON.parse(fs.readFileSync(source,'utf8')).terms),null,2));
