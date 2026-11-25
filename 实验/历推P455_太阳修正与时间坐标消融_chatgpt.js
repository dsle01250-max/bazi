const fs=require('fs');
function run(frozen,boundary,modern){
const csv=s=>s.trim().split("\n").slice(1).map(l=>l.split(",").map(Number)),br=csv(boundary),mr=csv(modern),U=3040,S=1110343,Y=S/U,N0=96961740,D0=Math.floor(N0*S/U),C=4441519/12160,fac=360/C,jd0=frozen.summary.jd0,mod=(x,y)=>((x%y)+y)%y,wrap=x=>mod(x+180,360)-180,sum=a=>a.reduce((s,v)=>s+v,0),mean=a=>sum(a)/a.length,mae=a=>mean(a.map(Math.abs)),cum=a=>a.reduce((s,v)=>(s.push(s.at(-1)+v),s),[0]),corr=(a,b)=>{let x=a.map(v=>v-mean(a)),y=b.map(v=>v-mean(b)),d=Math.sqrt(sum(x.map(v=>v*v))*sum(y.map(v=>v*v)));return d>1e-12?sum(x.map((v,i)=>v*y[i]))/d:null};
const an=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0],kn=an.map((a,i)=>i*Y/24+a/U);
function phase(t){let n=N0+Math.trunc((t-jd0)/Y),winter=n=>jd0+(Math.floor(n*S/U)-D0)+mod(n*S,U)/U;while(t<winter(n))n--;while(t>=winter(n+1))n++;return t-winter(n)}
function solar(t){let p=phase(t),i=kn.findIndex(v=>v>=p);if(i<=0)i=1;let slope=(an[i]-an[i-1])/U/(kn[i]-kn[i-1]);return{a:an[i-1]/U+slope*(p-kn[i-1]),rate:-slope}}
const A=t=>solar(t).a,sun=t=>mod(270+360*(phase(t)-A(t))/Y,360);
const T=(S+32.02)/U,Q=T/4,L=T/24,rs=[1237,1143,991,781,513,187],c=2*rs[1]-rs[0]-rs[2],B=[0,...rs.slice(0,4).map((v,i)=>(v+rs[i+1])/2+c/4)];B[0]=2*rs[0]-B[1];B.push(2*rs[4]-B[4],0);B[6]=2*rs[5]-B[5];
function prog(x){x=mod(x,T);let i=Math.floor(x/Q),zz=x-i*Q;if(i%2)zz=Q-zz;let j=Math.min(5,Math.floor(zz/L)),u=(zz-j*L)/L;return(sum(rs.slice(0,j))+B[j]*u+(B[j+1]-B[j])*u*u/2)*(i<2?1:-1)}
const g=(a,b=0)=>a+b/760,D0s=[g(71,735),214,60,13,31,31,13,60,214,g(71,736)],V0=[g(54,735),136,25,0,-g(8,473),-g(8,473),0,25,136,g(54,736)],ls=cum([g(38,201),g(113,596),g(31,685),g(6,693),g(16,367),g(16,367),g(6,693),g(31,685),g(113,596),g(38,201)]),K=[127/30,127/30,203/54,203/54,203/48,203/48,203/48,203/54,203/54,127/30,127/30].map(x=>x/760);
function base(r,i,anchor){if(anchor==="def")return [r.D.slice(),r.V.slice()];let nodes=ls.map((l,j)=>prog(br[i][4]+l)*K[j]),ds=nodes.slice(1).map((v,j)=>v-nodes[j]),d=D0s.map((v,j)=>v+ds[j]),v=V0.map((v,j)=>v+(v?ds[j]:0));v[2]+=ds[3];v[7]+=ds[6];return[d,v]}
function inverse(u){let t=u;for(let j=0;j<12;j++)t=u+A(t);return t}
const specs=[["base","none",1,"instant"],["new","new",1,"instant"],["new_reverse","new",-1,"instant"],["new_quarter","new",.25,"instant"],["new_night","new",1,"night"],["new_rate_wrong","new",1,"rate"],["old_1","old1",1,"instant"],["old_5","old5",1,"instant"],["old_8","old8",1,"instant"],["old_9","old9",1,"instant"],["old_1_reverse","old1",-1,"instant"],["coordinate","coordinate",1,"instant"],["coordinate_arc","coordinate_arc",1,"instant"]];
let out={},allRows=[],maxInv=0;
for(const anchor of ["def","mean"])for(const [label,mode,scale,unit] of specs){
let key=anchor+"_"+label,rows=frozen.rows.map((r,i)=>{let [d,v]=base(r,i,anchor),t=r.cnStart,z=cum(d),sample=x=>unit==="night"?A(jd0+Math.floor(x-jd0)):unit==="rate"?solar(x).rate:A(x),f=scale*(sample(t)-sample(t+z[1])),h=scale*(sample(t+z[8])-sample(t+z[9]));
if(mode==="new"){v[0]+=f;d[9]+=f;d[1]+=f;d[8]-=h;v[9]-=h;v[1]-=h}
if(mode.startsWith("old")){let j=Number(mode.slice(3)),a=scale*(sample(t)-sample(t+z[j]));v[0]+=a;d[9]+=a}
if(mode.startsWith("coordinate")){let u=t-A(t),times=z.map(x=>inverse(u+x));for(let j=0;j<10;j++){let old=d[j];d[j]=times[j+1]-times[j];if(mode==="coordinate_arc"&&v[j]!==0)v[j]+=(d[j]-old);maxInv=Math.max(maxInv,Math.abs(times[j]-A(times[j])-(u+z[j])))}}
let zz=cum(d),first=t+(zz[3]+zz[4])/2,last=t+(zz[6]+zz[7])/2,strict=d[4]+d[5],half=strict+(d[3]+d[6])/2,arc=-(v[4]+v[5])*fac,ref=mr[i];if(ref[0]!==r.id)throw Error("id mismatch");
return {id:r.id,f,h,strict,half,arc,first,last,closeT:sum(d)-(r.cnNext-t),closeA:wrap(sun(t)+sum(v)*fac-sun(r.cnNext)),invalid:d.some(x=>x<=0)||v.some((x,j)=>x*V0[j]<0),D:d,V:v,modernDays:ref[2]-ref[1],modernArc:ref[4],modernFirst:ref[1],modernLast:ref[2]};
});
out[key]={n:rows.length,invalid:rows.filter(r=>r.invalid).length,meanDays:mean(rows.map(r=>r.strict)),meanArc:mean(rows.map(r=>r.arc)),r: corr(rows.map(r=>r.strict),rows.map(r=>r.arc)),rModernD:corr(rows.map(r=>r.strict),rows.map(r=>r.modernDays)),rModernA:corr(rows.map(r=>r.arc),rows.map(r=>r.modernArc)),timeClosure:mae(rows.map(r=>r.closeT)),angleClosure:mae(rows.map(r=>r.closeA)),strictMAE:mae(rows.map(r=>r.strict-r.modernDays)),halfMAE:mae(rows.map(r=>r.half-r.modernDays)),arcMAE:mae(rows.map(r=>r.arc-r.modernArc)),firstMAE:mae(rows.map(r=>r.first-r.modernFirst)),lastMAE:mae(rows.map(r=>r.last-r.modernLast)),fMAE:mae(rows.map(r=>r.f)),hMAE:mae(rows.map(r=>r.h))};allRows.push({key,rows})
}
return {n:44,solar:{maxAbsAccum:Math.max(...an.map(x=>Math.abs(x/U))),maxAbsRate:Math.max(...kn.slice(1).map((x,i)=>Math.abs((an[i+1]-an[i])/U/(x-kn[i])))),maxInv},out,allRows}
}
console.log(JSON.stringify(run(JSON.parse(fs.readFileSync(process.argv[2],'utf8')),fs.readFileSync(process.argv[3],'utf8'),fs.readFileSync(process.argv[4],'utf8')),null,2));
