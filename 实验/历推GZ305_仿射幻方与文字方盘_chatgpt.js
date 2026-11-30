// GZ305: Node/V8; input from published figures, modular tests are modern controls.
function experiment(){
 const sum=a=>a.reduce((s,x)=>s+x,0),mod=(x,n)=>(x%n+n)%n,gcd=(a,b)=>b?gcd(b,a%b):a;
 const L=[4,9,2,3,5,7,8,1,6],P=[7,22,5,8,23,6,12,17,10,20,25,11,13,15,1,24,16,9,14,2,3,4,21,18,19],prior=[23,8,5,22,7,20,10,17,12,6,1,15,13,11,25,2,14,9,16,24,19,18,21,3,4];
 function lines(a,n){return [...Array.from({length:n},(_,i)=>sum(a.slice(i*n,i*n+n))),...Array.from({length:n},(_,i)=>sum(Array.from({length:n},(_,j)=>a[j*n+i]))),sum(Array.from({length:n},(_,i)=>a[i*n+i])),sum(Array.from({length:n},(_,i)=>a[i*n+n-1-i]))]}
 const examples=[["747",244,[248,253,246,247,249,251,252,245,250]],["111",106,[110,115,108,109,111,113,114,107,112]],["1185",390,[394,399,392,393,395,397,398,391,396]]].map(([name,d,a])=>({name,shift:d,a,match:a.every((x,i)=>x===L[i]+d),lines:lines(a,3)}));
 const mirror=Array.from({length:25},(_,i)=>P[Math.floor(i/5)*5+4-i%5]);
 function bases(n,a,d){let b=a+(n*n-1)*d,c=a+b,S=n*c/2,M=n*S,D=M+S,G=2*D;return [a,b,c,S-n*a,S,M,D,G,b*G];}
 const base747=bases(3,245,1),observed=[245,253,498,1511928,747,2241,2988,5976];
 const targets=[73,90,111,747,1185].map(t=>({t,orders:[3,4,5,6,7,8,9,10].map(n=>{let K=n*(n*n-1)/2,g=gcd(n,K),sol=[];for(let d=1;d<=t;d++){let a=(t-K*d)/n;if(Number.isInteger(a)&&a>0)sol.push([a,d]);}return {n,g,divisible:t%g===0,positiveCount:sol.length,examples:sol.slice(0,3)};})}));
 const mods=[7,9,12,28,60];let residue=mods.map(m=>{let c=new Set(),c2=new Set(),all=new Set(),recovered=new Set();for(let a=0;a<m;a++)for(let d=0;d<m;d++){let b=bases(3,a,d);c.add(b.slice(0,8).map(x=>mod(x,m)).join());c2.add([...b.slice(0,3),b[8],...b.slice(4,8)].map(x=>mod(x,m)).join());all.add(L.map(x=>mod(a+(x-1)*d,m)).join());recovered.add([mod(a,m),mod(b[1],m)].join());}return {m,input:m*m,foundations:c.size,productRootFoundations:c2.size,allCells:all.size,minMax:recovered.size}});
 const ab=Array.from({length:28},(_,i)=>((i%9)+1)*10**Math.floor(i/9));let bal=mods.map(m=>({m,ordinal:new Set(ab.map((_,i)=>i%m)).size,value:new Set(ab.map(x=>x%m)).size}));let joint=new Set(ab.map(x=>[x%4,x%7].join())).size;
 const names=["miftah","mighlaq","adl","asl","wafq","misaha","dabit","ghaya"];let rem=observed.map((x,i)=>({name:names[i],number:x,upper:x-51,lower:x-319,lower360:x<319?x+360-319:x-319}));
 return {examples,mirror,differences:mirror.map((x,i)=>[i+1,prior[i],x]).filter(x=>x[1]!==x[2]),priorLines:lines(prior,5),actualLines:lines(P,5),base747,observed,rem,targets,residue,ab,bal,joint};
}
function nj(records){const names=["Ardra","Hasta","PurvaAshadha","UttaraBhadra"],keys=["ka","pa","da","bha"];return names.map((name,i)=>{const x=records.find(v=>v.s===name);return {name,key:keys[i],left:x.left,right:x.right,front:x.frontAll,leftHas:x.left.includes("L:"+keys[i]),rightHas:x.right.includes("L:"+keys[i]),frontHas:x.frontAll.includes("L:"+keys[i]),ownAdjacent:x.frontAll[0]}})}
const fs=require('fs'),path=require('path');const old=JSON.parse(fs.readFileSync(path.join(__dirname,'历推GZ302_实际输出_chatgpt.json'),'utf8'));console.log(JSON.stringify({...experiment(),nj:nj(old.records)},null,2));
