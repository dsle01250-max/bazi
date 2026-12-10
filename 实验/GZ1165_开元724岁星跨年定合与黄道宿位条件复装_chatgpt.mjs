import { readFileSync } from 'node:fs';
function run(I){
const sum=x=>x.reduce((s,v)=>s+v,0),mod=(x,m)=>((x%m)+m)%m,Y=I.S/I.U,T=4*I.Q,C=I.C/I.U,base=BigInt(I.N)*BigInt(I.S)/BigInt(I.U),r=I.r,c=2*r[1]-r[0]-r[2],B=[0,0,0,0,0,0,0];
for(let i=1;i<=4;i++)B[i]=(r[i-1]+r[i])/2+c/4;B[0]=2*r[0]-B[1];B[5]=2*r[4]-B[4];B[6]=2*r[5]-B[5];
const progress=(x,mode)=>{let a=mod(x,T),i=Math.floor(a/I.Q),z=a-i*I.Q;if(i%2)z=I.Q-z;let j=Math.min(5,Math.floor(z/I.L)),f=(z-j*I.L)/I.L;return (sum(r.slice(0,j))+(mode==="linear"?r[j]*f:B[j]*f+(B[j+1]-B[j])*f*f/2))*(i<2?1:-1)};
const raw=n=>BigInt(I.N+n)*BigInt(I.S),night=n=>Number(raw(n)/BigInt(I.U)-base),winter=n=>night(n)+Number(raw(n)%BigInt(I.U))/I.U,origin=n=>Number((BigInt(I.N+n)*3414n)%111037975n)/304000;
const solar=(t,mode)=>{let n=0;while(t<winter(n))n--;while(t>=winter(n+1))n++;let x=t-winter(n),k=I.solar.map((a,i)=>i*Y/24+(mode==="true"?a/I.U:0));let j=k.findIndex(v=>v>x)-1;if(j<0)j=23;return {n,x,j,correction:(I.solar[j]+(I.solar[j+1]-I.solar[j])*(x-k[j])/(k[j+1]-k[j]))/I.U}};
const locate=(x,width)=>{x=mod(x,sum(width));let i=0;while(i<27&&x>=width[i])x-=width[i++];return {lodge:I.names[i],du:x}};
const R=I.red.slice();R[3]+=(779.75/I.U);const redWinter=n=>locate(sum(R.slice(0,3))+9+Number((raw(n)*4n)%4441519n)/12160,R);
const correction=x=>{let a=mod(x,C),i=Math.floor(a/(C/4)),z=a%(C/4),d=Math.min(z,C/4-z,45),k=Math.min(9,Math.floor(d/5)),v=0;for(let l=0;l<k;l++)v+=(12-l)*5;if(k<9)v+=(12-k)*(d-k*5);return v/120*(i%2?-1:1)};
const rows=[];
for(let [key,p] of [["new",I.prev],["old",I.oldPrev]])for(let anchor of [-1,0])for(let mode of ["linear","quad"])for(let axis of ["mean","true"]){
let n=anchor,O=origin(n),x=p-night(n)-O,g=progress(x,mode),ordinary=p+g*I.stages[0].K/760,s=solar(ordinary,axis),t=ordinary+s.correction,phase=x+t-p,l=0,nodes=[];
for(let row of I.stages){nodes.push(progress(phase+l,mode)*row.K/760);l+=row.L}nodes.push(progress(phase+l,mode)*I.stages[0].K/760);
let d0=I.stages.map(x=>x.D),v0=I.stages.map(x=>x.V),delta=nodes.slice(1).map((v,j)=>v-nodes[j]);
let d=d0.map((v,i)=>v+delta[i]),v=v0.map((v,i)=>v===0?0:v+(v<0?-delta[i]:delta[i]));v[1]+=delta[2]+2*delta[3];v[6]+=delta[5]+2*delta[4];
const z=d.reduce((s,x)=>(s.push(s.at(-1)+x),s),[0]);
const elapsed=I.offset-t,sol=solar(t,axis),rw=redWinter(sol.n),winterYellow=rw.du+correction(-rw.du);
const sunOffset=(sol.x-sol.correction)*C/Y;const variants=[];
for(let [m,dd,vv] of [["nominal",d0,v0],["boundary_transfer_proxy",d,v]]){
let cum=0,ang=0,idx=-1;
for(let i=0;i<dd.length;i++){if(elapsed<cum+dd[i]){idx=i;let h=elapsed-cum,step=[9/2,-6/5,0,-11/6,-11/6,0,6/5,-9/2][i]/760;if(i===4)step=11/6/760;const mean=vv[i]/dd[i],vstart=mean-step*(dd[i]-1)/2,k=Math.floor(h),f=h-k;const partial=k*vstart+step*k*(k-1)/2+f*(vstart+step*k);let pred=ang+partial;let yy=locate(winterYellow+sunOffset+pred,I.yellow),direct=locate(9.5+sunOffset+pred,I.yellow);variants.push({model:m,idx:i+1,elapsedInStage:h,angle:pred,winterYellow,sunOffset,generatedAnchor:yy,constantAnchor:direct,targetErrorGenerated:yy.lodge===I.target.lodge?yy.du-I.target.du:null});break}cum+=dd[i];ang+=vv[i]}
}
rows.push({key,anchor,mode,axis,O,x,g,ordinary,solar:s,t,phase,elapsed,nodes,delta,d,v,z,variants});
}
let primary=rows.filter(r=>r.key==="new"&&r.anchor===-1);
const checks={boundaryMeans:B.slice(0,6).every((b,i)=>(b+B[i+1])/2===r[i]),Q6L:Math.abs(I.Q-6*I.L)<1e-10,Tconsistent:Math.abs(T-(I.S+I.delta)/I.U)<1e-10,finite:rows.every(x=>Number.isFinite(x.t)),solarBound:rows.every(x=>Math.abs(x.solar.correction)<=7366/I.U),dateShared:rows.every(x=>Math.abs(x.elapsed+x.t-I.offset)<1e-9),rowCount:rows.length===16,validStage:rows.every(x=>x.variants.length===2&&x.d.every(d=>d>0)),redAnchor: redWinter(0).lodge==="斗"&&redWinter(-1).lodge==="斗",sameEvent: Math.abs(night(-1)+(I.P.new-Number((raw(-1)/BigInt(I.U)*BigInt(I.U)*100n)%BigInt(I.P.new)))/304000-I.prev)<1e-9};
return {Y,T,C,B,redWinter:[redWinter(-1),redWinter(0)],rows,primary,checks};
}
const I=JSON.parse(readFileSync(new URL("../原始证据/GZ1165_开元724岁星跨年定合与黄道宿位条件复装输入_chatgpt.json",import.meta.url),'utf8'));const o=run(I);if(!Object.values(o.checks).every(Boolean))throw Error('check failed');console.log(JSON.stringify(o,null,2));
