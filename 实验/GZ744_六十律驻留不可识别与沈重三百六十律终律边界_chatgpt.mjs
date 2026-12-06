import {readFileSync} from "node:fs";
function run(f,prior){
 const checks=[],ok=(n,b)=>{if(!b)throw Error(n);checks.push(n)};
 const r=prior.chain.slice().sort((a,b)=>a.i-b.i),non=r.filter(x=>x.g>=7);
 const ex=(x)=>{let a=BigInt(x.num),k=0;while(a>1n){a/=2n;k++}return k};
 const gaps=r.map((x,i)=>{const z=r[(i+1)%60];return {i,name:x.name,g:x.g,days:x.days,group:x.m,forward:[ex(z)-ex(x)-(i===59?1:0),z.g-x.g],backward:null}});
 gaps.forEach((x,i)=>x.backward=gaps[(i+59)%60].forward);
 const bucket=(key)=>{let g={};for(let x of gaps.filter(x=>x.g>=7)){let k=JSON.stringify(key==="both"?[x.backward,x.forward]:x[key]);(g[k]??=[]).push(x)}return Object.entries(g).map(([key,x])=>({key,n:x.length,hist:Object.fromEntries([5,6,7,8].map(d=>[d,x.filter(a=>a.days===d).length])),max:Math.max(...[5,6,7,8].map(d=>x.filter(a=>a.days===d).length)),example:x.slice(0,4).map(a=>[a.name,a.days])}))};
 const forward=bucket("forward"),backward=bucket("backward"),joint=bucket("both"),max=Object.fromEntries(Object.entries({forward,backward,joint}).map(([k,v])=>[k,v.reduce((s,x)=>s+x.max,0)]));
 let possible=1n;
 const groups=f.months.map(m=>{let a=r.filter(x=>x.m===m.m),p=a.filter(x=>x.g<7),b=a.filter(x=>x.g>=7),T=m.days-p.length,n=b.length,lo=Math.floor(T/n),rem=T%n;let allowed=b.filter(x=>x.days===lo||x.days===Math.ceil(T/n)).length;
 let count=0;let exact=false;function rec(arr,sum){if(arr.length===n){if(sum===T){count++;if(arr.every((v,i)=>v===b[i].days))exact=true}return;}for(let d=5;d<=8;d++)if(sum+d+5*(n-arr.length-1)<=T&&sum+d+8*(n-arr.length-1)>=T)rec([...arr,d],sum+d)}
 rec([],0);possible*=BigInt(count);return {m:m.m,name:m.base,T,n,lo,rem,hi:Math.ceil(T/n),actual:b.map(x=>x.days),allowed,count,nativeBalanced:allowed===n,exact}});
 const predTotal=groups.reduce((s,x)=>s+x.allowed,0);
 const all=Array.from({length:360},(_,g)=>{let a=2n**BigInt(g),b=3n**BigInt(g);while(2n*a<=b)a*=2n;return {g,a,b}});
 const cmp=(x,y)=>{const z=x.a*y.b-y.a*x.b;return z>0n?-1:z<0n?1:0};
 const printed=[34,27,34,27,34,27,27,34,27,34,27,28];
 function divide(a){let sorted=a.slice().sort(cmp),base=sorted.filter(x=>x.g<12);let divisions=base.map((x,i)=>{let st=sorted.indexOf(x),en=i===11?360:sorted.indexOf(base[i+1]);return {m:i,name:f.months[i].base,g:x.g,count:en-st,printed:printed[i],equal:en-st===printed[i],meanDays:365.25/12/(en-st),old:sorted.slice(st,en).map((y,j)=>({g:y.g,pos:j,name:prior.chain[y.g]?.name})).filter(y=>y.name)}});
 let updown={down:a.slice(0,-1).filter((x,i)=>cmp(x,a[i+1])<0).length,up:a.slice(0,-1).filter((x,i)=>cmp(x,a[i+1])>0).length};
 return {divisions,updown,head:sorted.slice(0,3).map(x=>x.g),tail:sorted.slice(-3).map(x=>x.g),lastLength:Number(a[359].a)/Number(a[359].b),match:divisions.filter(x=>x.equal).length,order:sorted.map(x=>x.g)}}
 const baseline=divide(all),terminal=divide(all.map(x=>x.g===359?{...x,b:2n*x.b}:x));
 const rounds=["floor","round","ceil"].map(method=>{let a=[177147],dirs=[];for(let i=1;i<360;i++){let z=a[i-1]*2/3,down=z>177147/2;if(!down)z*=2;a.push(Math[method](z));dirs.push(down)}const ss=a.map((v,g)=>({v,g})).sort((a,b)=>b.v-a.v||a.g-b.g),base=ss.filter(x=>x.g<12);return {method,counts:base.map((x,i)=>(i===11?360:ss.indexOf(base[i+1]))-ss.indexOf(x)),down:dirs.filter(Boolean).length,up:dirs.filter(x=>!x).length}});
 const pairCount=Array.from({length:30},(_,i)=>({i,sum:r[2*i].days+r[2*i+1].days})),pairHist=Object.fromEntries([...new Set(pairCount.map(x=>x.sum))].map(k=>[k,pairCount.filter(x=>x.sum===k).length]));
 ok("53 nonprincipal",non.length===53&&non.reduce((s,x)=>s+x.days,0)===359);
 ok("partition total",printed.reduce((s,x)=>s+x,0)===360&&terminal.divisions.reduce((s,x)=>s+x.count,0)===360);
 ok("original allocation feasible",groups.every(x=>x.exact));
 ok("gap upper bounds",Object.values(max).every(x=>x===21));
 ok("equal share support",predTotal===45&&groups.filter(x=>x.nativeBalanced).length===6);
 ok("group underdetermination",possible===43289126816000000n);
 ok("standard mismatch",baseline.match===10&&baseline.updown.down===149&&baseline.updown.up===210);
 ok("terminal exception restores",terminal.match===12&&terminal.updown.down===150&&terminal.updown.up===209&&terminal.tail[2]===359);
 ok("rounding no rescue",rounds.every(x=>x.counts.join()===baseline.divisions.map(y=>y.count).join()&&x.down===149&&x.up===210));
 ok("uniform pairs rejected",pairHist[12]===9);
 return {checks,gaps,forward,backward,joint,max,groups,predTotal,possible:String(possible),printed,baseline,terminal,rounds,pairCount,pairHist,scope:"Frozen GZ742/743. Gap classes exact ratio exponents, adjacent gaps circular octave. Equal-share candidates use observed block total after seven gates, not independent prediction. 360 extrapolation exact ideal ratio topology vs Sui printed counts; terminal octave exception is inferred, not explicit ancient procedure. No full 360-name verification or real calendrical dates."};
}
const read=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(run(read("原始证据/GZ742_京房六十律三百六十六日与中央土宫声双址反证实际输出_chatgpt.json"),read("原始证据/GZ743_五子日音双模型与京房六十律相生驻留双序实际输出_chatgpt.json")),null,2));
