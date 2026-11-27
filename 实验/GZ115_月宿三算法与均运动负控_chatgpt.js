// GZ115: finite monthly mansion model, mean-motion controls, no ephemeris
const a="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸".split(""),b=a.filter(x=>x!=="牛"),start="危奎胃毕星柳张翼角房箕牛".split(""),full="翼角氐心箕女室娄昴觜鬼星".split(""),mod=(x,n)=>((x%n)+n)%n;
const A=start.map(x=>a.indexOf(x)),signed=A.map((x,i)=>mod(A[(i+1)%12]-x+14,28)-14);
let rows=[];
for(let m=0;m<12;m++){let pairs=Array.from({length:30},(_,j)=>[a[mod(A[m]+j,28)],a[mod(10+2*m+j,28)],b[mod(b.indexOf(full[m])+j-14,27)]]);rows.push({m:m+1,start:start[m],X28:a[mod(10+2*m,28)],X27:b[mod(b.indexOf(full[m])-14,27)],d10:pairs[9],match28:pairs.filter(r=>r[0]===r[1]).length,match27:pairs.filter(r=>r[0]===r[2]).length});}
let opt=[];for(let s of [1,-1])for(let c=0;c<28;c++){let n=0;for(let m=0;m<12;m++)for(let d=0;d<30;d++)n+=mod(A[m]+d,28)===mod(s*(10+2*m+d)+c,28);opt.push({s,c,n});}
const syn=29.530588853,sid=27.321661,meanstep=28*(syn/sid-1),err=Array.from({length:30},(_,i)=>i*360*(1/28-1/sid));
console.log({A,signed,sum:signed.reduce((x,y)=>x+y,0),rows,match28:rows.reduce((s,r)=>s+r.match28,0),match27:rows.reduce((s,r)=>s+r.match27,0),best:opt.sort((a,b)=>b.n-a.n).slice(0,5),boundary:[29,30].map(L=>({L,jump:A.map((x,i)=>mod(A[(i+1)%12]-x-L,28))})),meanstep,rms:Math.sqrt(signed.reduce((x,y)=>x+(y-meanstep)**2,0)/12),year:[12,13].map(n=>({n,moonSigned:mod(n*syn*360/sid+180,360)-180,solarMean:n*syn*360/365.2422%360})),dates:[1,10,15,29,30].map(d=>({d,table:(d-1)*360/28,moon:(d-1)*360/sid,elongation:(d-1)*360/syn,delta:err[d-1]})),rmse:Math.sqrt(err.reduce((s,e)=>s+e*e,0)/30)});
let solar=Array.from({length:12},(_,i)=>({m:i+1,b:mod(i+2,12),S:mod(-i,12)}));console.log({solarBefore:solar.filter(r=>r.S===mod(2-r.b,12)).length,solarAfter:solar.filter(r=>r.S===mod(1-r.b,12)).length});
if(a[mod(A[0]+9,28)]!=="参")throw Error("example");