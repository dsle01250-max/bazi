const fs=require('fs');
function run(f){
const U=3040,S=1110343,Y=S/U,A=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0],E=A.slice(0,24).map((a,i)=>a-A[i+1]),H=E.map(e=>(S/24-e)/U),R=E.map((e,i)=>e/H[i]),sum=a=>a.reduce((s,x)=>s+x,0),mean=a=>sum(a)/a.length,mae=a=>mean(a.map(Math.abs)),max=a=>Math.max(...a.map(Math.abs)),cum=a=>a.reduce((r,x)=>(r.push(r.at(-1)+x),r),[0]),near=x=>Math.floor(x+.5),round100=x=>Math.sign(x)*near(Math.abs(x)*100)/100,corr=(a,b)=>{let x=a.map(v=>v-mean(a)),y=b.map(v=>v-mean(b));return sum(x.map((v,i)=>v*y[i]))/Math.sqrt(sum(x.map(v=>v*v))*sum(y.map(v=>v*v)))};
const M=R.map((r,i)=>(E[i]+E[(i+1)%24])/(H[i]+H[(i+1)%24])),s=R.map((r,i)=>2*(R[(i+1)%24]-r)/(H[i]+H[(i+1)%24]));
let solar={};const Hf=H.map(h=>Math.floor(h*120)/120),Hr=H.map(h=>near(h*120)/120);
for(let axis of ["exact","chen_floor","chen_round"])for(let mode of ["prev_slope","prev_d_on_H","next_ordinary","area","area_rounded","midpoint100"]){
let h=axis==="exact"?H:axis==="chen_floor"?Hf:Hr,r=E.map((e,i)=>e/h[i]),m=r.map((v,i)=>(E[i]+E[(i+1)%24])/(h[i]+h[(i+1)%24])),d=r.map((v,i)=>v-r[(i+1)%24]),sl=d.map((v,i)=>-2*v/(h[i]+h[(i+1)%24]));
let rows=E.map((e,i)=>{let special=i%6===5,j=(i+1)%24,v=m[i]+d[i],k=sl[i];
if(special){v=m[i-1];k=sl[i-1];if(mode==="prev_d_on_H")k=-d[i-1]/h[i];if(mode==="next_ordinary")k=(m[j]+d[j]-v)/h[i];if(["area","area_rounded","midpoint100"].includes(mode))k=2*(e/h[i]-v)/h[i]}
if(mode==="area_rounded"){v=round100(v);k=round100(k)}
let hh=H[i],a=v*hh+k*hh*hh/2;
if(mode==="midpoint100"){let n=Math.floor(hh),tail=hh-n;a=sum(Array.from({length:n},(_,j)=>round100(v+k*(j+.5))))+tail*round100(v+k*(n+tail/2))}
return {i,H:hh,h,E:e,v,k,end:v+k*hh,res:a-e,area:a,special};});
for(let i=0;i<24;i++)rows[i].jump=rows[(i+1)%24].v-rows[i].end;
solar[axis+"_"+mode]={ordinaryMax:max(rows.filter(x=>!x.special).map(x=>x.res)),specialResiduals:rows.filter(x=>x.special).map(x=>x.res),annualResidual:sum(rows.map(x=>x.res)),maxJump:max(rows.map(x=>x.jump)),specialJumps:rows.filter(x=>x.special).map(x=>x.jump),rows};
}
// Quantization candidates, frozen P455 day coordinate / angle sequences.
function alloc(D,scale,mode){let X=D.map(x=>x*scale),fl=X.map(Math.floor),r=X.map((x,i)=>x-fl[i]),target=near(sum(X)),q=fl.slice();if(mode==="prefix"){let C=cum(X).map(near);q=C.slice(1).map((v,i)=>v-C[i])}
else if(mode==="largest"){let idx=r.map((_,i)=>i).sort((a,b)=>r[b]-r[a]||a-b);for(let i of idx.slice(0,target-sum(fl)))q[i]++}
else if(mode==="pair"){let active=r.map((v,i)=>i).filter(i=>r[i]>1e-10);while(active.length>1){active.sort((a,b)=>r[a]-r[b]||a-b);let lo=active[0],hi=active.at(-1),a=r[lo]+r[hi];if(a>=1){q[hi]++;r[lo]=a-1;active.pop();if(r[lo]<1e-10)active.shift()}else{r[hi]=a;active.shift()}}if(active.length)q[active[0]]+=near(r[active[0]])}
else if(mode==="independent")q=X.map(near);
if(mode!=="independent"&&sum(q)!==target)throw Error("allocation");return q.map(x=>x/scale)}
const allocs={};for(let key of ["def_base","mean_base","def_coordinate","mean_coordinate"]){let group=f.allRows.find(x=>x.key===key).rows;for(let scale of [760,1])for(let mode of ["prefix","largest","pair","independent"]){let rows=group.map(r=>{let q=alloc(r.D,scale,mode),b=cum(r.D),z=cum(q),delta=z.map((v,i)=>v-b[i]),strict=q[4]+q[5],half=strict+(q[3]+q[6])/2;return {id:r.id,q,delta,strict,half,arc:r.arc,modernDays:r.modernDays,close:r.closeT+delta[10],boundary:delta.slice(1),seg:q.map((v,i)=>v-r.D[i]),total:delta[10],invalid:q.some((v,i)=>v<=0&&r.V[i]!==0)}});let kk=key+"_"+scale+"_"+mode;allocs[kk]={n:rows.length,invalid:rows.filter(r=>r.invalid).length,segMAE:mae(rows.flatMap(r=>r.seg)),boundaryMAE:mae(rows.flatMap(r=>r.boundary)),boundaryMax:max(rows.flatMap(r=>r.boundary)),totalMAE:mae(rows.map(r=>r.total)),totalMax:max(rows.map(r=>r.total)),closeMAE:mae(rows.map(r=>r.close)),strictMAE:mae(rows.map(r=>r.strict-r.modernDays)),halfMAE:mae(rows.map(r=>r.half-r.modernDays)),r:corr(rows.map(r=>r.strict),rows.map(r=>r.arc)),rows};}}
return {solar,allocs};
}
console.log(JSON.stringify(run(JSON.parse(fs.readFileSync(process.argv[2],'utf8'))),null,2));
