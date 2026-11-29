// GZ251 exact integer ticks. Equivalent V8 program actually executed.
const D=2160,Y=365.25*D;
const A=Array.from({length:82},(_,i)=>i*4.5*D).concat(Y);
const B=Array.from({length:82},(_,i)=>i*9740);
const grids=[60,24,72,12,9,3].map(n=>{const g=Array.from({length:n+1},(_,i)=>i*Y/n),inside=g.slice(1,-1),ca=inside.filter(t=>A.includes(t)),cb=inside.filter(t=>B.includes(t));return {n,A:ca.length,B:cb.length,Bdays:cb.map(t=>t/D)}});
const overlap=(x,y)=>{let hist={},rev={},pairs=0;for(let i=0;i<x.length-1;i++)for(let j=0;j<y.length-1;j++)if(Math.max(x[i],y[j])<Math.min(x[i+1],y[j+1])){hist[i]=(hist[i]||0)+1;rev[j]=(rev[j]||0)+1;pairs++}const counts=o=>Object.values(o).reduce((a,v)=>(a[v]=(a[v]||0)+1,a),{});return {pairs,forward:counts(hist),reverse:counts(rev)}};
const G=Array.from({length:61},(_,i)=>i*Y/60),day=Array.from({length:366},(_,i)=>i*D).concat(Y);
const p=Array.from({length:729},(_,n)=>({h:Math.floor(n/9),r:n%9,day:n%2===0}));
const keys=new Set(p.map(x=>[Math.floor(x.h/27),Math.floor(x.h/9)%3,Math.floor(x.h/3)%3,x.h%3,Math.floor(x.r/3),x.r%3].join("")));
const matches=[0,1,2,2,3,4],labels=["中","周","礥","闲","少","戾"];
const rows=matches.map((q,h)=>{let a=9720*h,b=a+9720;return {h,name:labels[h],target:q,start:Math.floor(a/(Y/60)),mid:Math.floor((a+b)/2/(Y/60)),end:Math.floor((b-1)/(Y/60))}});
const quarter=[0,20,40,60].map((h,i)=>({h,quarter:i,offsetA:(h*9720-i*Y/4)/D,offsetB:(h*9740-i*Y/4)/D}));
console.log(JSON.stringify({D,Y,Aend:A.at(-2)/D,Bend:B.at(-1)/D,maxShift:(B[80]-A[80])/D,grids,overlapA:overlap(A,G),overlapB:overlap(B,G),dayA:overlap(A,day),dayB:overlap(B,day),dayZan:p.filter(x=>x.day).length,nightZan:p.filter(x=>!x.day).length,naiveDayMatches:p.filter(x=>x.day===(x.r%2===0)).length,keys:keys.size,rows,score:["start","mid","end"].map(k=>rows.filter(x=>x[k]===x.target).length),quarter},null,2));
