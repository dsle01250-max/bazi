// GZ852 exact V8 function; Node replay from repo root
import fs from 'node:fs';
function experiment(oldCode,nayin){
 const src=oldCode.match(/const src=`([^`]+)`/)[1].trim().split(/\s+/),E="木火土金水",mod=(x,n)=>(x%n+n)%n,rows=src.map(s=>[...s].map(e=>E.indexOf(e))),key=[0,0,4,4,3,3,0,0,4,4,3,3],F=[3,4,1,2,0],rel=(x,y)=>mod(y-x,5),peb=(x,y)=>[x===2||x===4?"O":"X","OX","OO","XX","OOO"][rel(x,y)];
 const hist=(a)=>{const m={};for(const k of a)m[k]=(m[k]||0)+1;const h={};for(const v of Object.values(m))h[v]=(h[v]||0)+1;return {n:Object.keys(m).length,h}};
 const pairs=rows.flatMap((x,i)=>rows.map((y,j)=>({i,j,d:mod(j-i,60),r:x.map((v,k)=>rel(v,y[k])),p:x.map((v,k)=>peb(v,y[k]))})));
 const proj=xs=>hist(xs.map(x=>x.join(",")));
 const groups=new Map();for(const p of pairs){const k=p.r.join(",");if(!groups.has(k))groups.set(k,new Set());groups.get(k).add(p.d)}
 const body=rows.map((x,g)=>({g,p:x[0],l:x[1],n:x[2],key:key[g%12],expected:F[rel(key[g%12],x[0])]}));
 const affine=[];for(let a=0;a<5;a++)for(let b=0;b<5;b++)affine.push({a,b,n:F.filter((v,i)=>v===mod(a*i+b,5)).length});
 const shifts=Array.from({length:5},(_,s)=>({s,relation:rows[0].length&&Array.from({length:25},(_,i)=>[Math.floor(i/5),i%5]).every(([x,y])=>rel(x,y)===rel(mod(x+s,5),mod(y+s,5))),pebbles:Array.from({length:25},(_,i)=>[Math.floor(i/5),i%5]).filter(([x,y])=>peb(x,y)===peb(mod(x+s,5),mod(y+s,5))).length}));
 const R=proj(pairs.map(x=>x.r)),P=proj(pairs.map(x=>x.p)),R4=proj(pairs.map(x=>x.r.slice(0,4))),P4=proj(pairs.map(x=>x.p.slice(0,4)));
 const examples=[pairs.find(x=>x.i===41&&x.j===15),pairs.find(x=>x.i===41&&x.j===42)];
 const ambiguous=[...groups.values()].filter(s=>s.size>1).length;
 const checks={oldRows:rows.length===60&&rows.every(x=>x.length===5),body:body.every(x=>x.n===x.expected),nayin:rows.every((x,i)=>E[x[2]]===nayin.sex[i].element),nonAffine:Math.max(...affine.map(x=>x.n))===3,spirit:rows.every(x=>x[4]===mod(x[1]-1,5)),pairs:pairs.length===3600,relationRedundancy:R.n===555&&R4.n===R.n&&pairs.every(x=>x.r[1]===x.r[4]),pebbleExtra:P.n===958&&P4.n===915,rotation:shifts.every(x=>x.relation)&&shifts.filter(x=>x.pebbles===25).length===1,ambiguous:ambiguous===400,example1:examples[0].p.join(",")==="OO,OOO,OX,OO,OOO",example2:examples[1].p.join(",")==="OX,X,XX,OOO,X"};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
 return {scope:"Frozen GZ373 Table 23 labels indexed by nominal sexagenary address, not actual calendar dates. Pebble counts per modern Henning-derived table; OOO is normalized numeric count, not claim about all printed almanac symbols. Comparison is structural, not personal prognosis.",order:E,fields:["power","life","body","fortune","spirit"],body,F,affine,shifts,R,R4,P,P4,ambiguous,examples,pairs,checks};
}
const oldCode=fs.readFileSync('实验/历推GZ373_五元素与禄命驿马_chatgpt.js','utf8');
const nayin=JSON.parse(fs.readFileSync("原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json",'utf8'));
console.log(JSON.stringify(experiment(oldCode,nayin),null,2));
