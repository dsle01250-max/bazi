const R=[12.1,9.2,16.3,5.6,6.5,19.1,10.4,25.2,7.2,11.35,8.9575,15.4,17.1,8.6,16.6,11.8,15.6,11.3,17.4,0.05,11.1,33.3,2.2,13.3,6.3,17.25,18.75,17.3];
function run(R,records){
const C=365.2575,Q=C/4,k=360/C,Y=365.2425,S=29.530593,T=27.5546,M=13.36875,mod=(x,m)=>((x%m)+m)%m,wrap=(x,m)=>mod(x+m/2,m)-m/2,sum=a=>a.reduce((s,v)=>s+v,0),stat=a=>({n:a.length,rmse:a.length?Math.sqrt(sum(a.map(x=>x*x))/a.length):null,max:a.length?Math.max(...a.map(Math.abs)):null,bias:a.length?sum(a)/a.length:null});
const names="角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫".split("");
const rb=R.map((_,i)=>sum(R.slice(0,i))),r0=mod(rb[10]+6+315.1075,C);
const drift=n=>{let j=Math.floor(n/100);return (mod(n*(3652425-j)+3151075,3652575+j)-3151075)/1e4};
const delta=(a,K)=>{let j=Math.floor(mod(a,C)/Q),u=mod(a,Q),x=Math.min(u,Q-u);return (j%2?-1:1)*x*(K-x)/1000},F=(a,e)=>a+delta(a-e.N,e.K);
const groups={};for(let e of records)(groups[e.n+"/"+e.Rp]??=[]).push(e);
let pairs=[],errs={span:[],common:[],nextBoundary:[],wrongPreviousRow:[],wrongNextRow:[],wrongPreviousRowAbs:[],wrongNextRowAbs:[],newOnly:[]},cross={same:0,changed:0},bad=0;
for(let es of Object.values(groups)){
es.sort((a,b)=>a.j-b.j);
let n=es[0].n,rb0=rb.map((b,i)=>({x:b-r0-drift(n),i}));
const prev=(x)=>rb0.map(b=>({...b,x:b.x+C*Math.floor((x-b.x)/C)})).sort((a,b)=>b.x-a.x)[0];
const next=(x)=>rb0.map(b=>({...b,x:b.x+C*Math.ceil((x-b.x)/C)})).sort((a,b)=>a.x-b.x)[0];
for(let j=1;j<es.length;j++){
const o=es[j-1].src,z=es[j].src,N0=o.N,N1=N0+wrap(z.N-N0,C/2),a=N0-Q,b=N1,nn={N:N1,K:z.K};
let u=prev(b),w=next(b),old=prev(N0),before=prev(u.x-.000001),after=next(u.x+.000001);
let ref=F(b,o)-F(a,o),common=F(u.x,o)-F(a,o)+F(b,nn)-F(u.x,nn);
const alt=F(w.x,o)-F(a,o)+F(b,nn)-F(w.x,nn);
const wrongP=F(before.x,o)-F(a,o)+F(b,nn)-F(u.x,nn),wrongN=F(after.x,o)-F(a,o)+F(b,nn)-F(u.x,nn);
const vals={span:b-a,newOnly:F(b,nn)-F(a,nn),common,nextBoundary:alt,wrongPreviousRow:wrongP,wrongNextRow:wrongN};
for(let [key,v] of Object.entries(vals))errs[key].push((v-ref)*k);
errs.wrongPreviousRowAbs.push((wrongP-common)*k);errs.wrongNextRowAbs.push((wrongN-common)*k);
let changed=old.i!==u.i;cross[changed?"changed":"same"]++;bad+=+(u.x<a||u.x>b);
pairs.push({n,Rp:es[0].Rp,j0:es[j-1].j,j1:es[j].j,oldMansion:names[old.i],newMansion:names[u.i],changed,bridgeMansion:names[u.i],oldRowBefore:names[before.i],oldRowAfter:names[after.i],common:common*k,ref:ref*k,previousRowError:(wrongP-common)*k,nextRowError:(wrongN-common)*k});
}}
const V=[14.6764,14.5573,14.4029,14.213,13.9877,13.7271,13.4446,13.2353,12.9475,12.6948,12.4777,12.296,12.1496,12.0462,12.0852,12.2122,12.3752,12.573,12.8063,13.0753,13.3377,13.5712,13.8511,14.0955,14.3046,14.4782,14.6163,14.7154];
const cv=[0];for(let i=0;i<27;i++)cv.push(cv.at(-1)+V[i]);const arc=cv.at(-1)+V[27]*(T-27);
const primitive=u=>{let j=Math.floor(u/T),a=u-j*T,i=Math.min(27,Math.floor(a));return j*arc+cv[i]+V[i]*(a-i)};
const p=x=>x*(11110000-(325*x+28100)*x)/1e8,q=x=>.11081575-.0005815*x-.00000975*x*(x-1);
const lunar=u=>{u=mod(u,T);let z=T/2;return u<6.888?-p(u/.082):u<z?-p((z-u)/.082):u<z+6.888?p((u-z)/.082):p((T-u)/.082)};
const v=u=>{u=mod(u,T);return u<=6.642?1.0962+q(u/.082):u<=7.052?1.0962:u<=20.4193?1.0962-q(Math.abs(T/2-u)/.082):u<=20.8293?1.0962:1.0962+q((T-u)/.082)};
const solar=t=>{t=mod(t,Y);let z=Y/2,ps=x=>x*(5133200-(31*x+24600)*x)/1e8,ns=x=>x*(4870600-(27*x+22100)*x)/1e8;return t<=88.909225?ps(t):t<z?ns(z-t):t<=z+93.712025?-ns(t-z):-ps(Y-t)};
const day=t=>Math.floor(t+.06)-.06,idx=t=>Math.floor(mod(t,T));
function frac(d,mid,dusk){let e=23.9*k*Math.PI/180,decl=Math.asin(-Math.sin(e)*Math.cos((d-mid+solar(d-mid))*k*Math.PI/180))*180/Math.PI,dawn=.225-.059204*decl/(23.9*k);return dusk?1-dawn:dawn}
function bisect(f,l,r){let fl=f(l),fr=f(r);if(fl*fr>0)throw Error("unbracketed");for(let j=0;j<48;j++){let m=(l+r)/2;if(m===l||m===r)return m;let fm=f(m);if(fl*fm<=0){r=m;fr=fm}else{l=m;fl=fm}}return (l+r)/2}
let results={};
for(let mode of ["none","india"]){
let hist={},midnightHist={},trigger=[],all=[],triggerNo27=0,triggerCount=0,phaseFloatTrigger=0,midnightTrigger=0,midnightAgreement=0,wrongMinus=[],corrected=[],raw=[],drop27=[],dropLast=[],nSeq=[],unconditional=[],nonTriggerMinus=[],other=[],correctionShape=[],triggerRecords=[];
for(let N of [0,19,313,166,319,95,241,47,287,62,222])for(let [Rp,U] of [[20.185,13.1904],[20.205,13.0205]]){
let mid=N*(3652425-Math.floor(N/100))/1e4,start=mid-mod(mid+Rp,S),ts0=i=>start+i*S/4,d1=i=>{let t=ts0(i);return t+.082*(solar(t-mid)+lunar(t+U))/v(t+U)};
const corr=t=>mode==="none"?0:(2+29/60)*Math.sin(2*Math.PI*(t-start)/S)*Math.cos(2*Math.PI*((t-start)/S-(t+U)/T));
const at=i=>{let t=ts0(i),tt=d1(i);if(mode==="none")return tt;const f=x=>(x-t)*360/S-(solar(x-mid)+lunar(x+U))*k;return bisect(x=>f(x)-f(tt)+corr(x),t-.9,t+.9)};
for(let i=-8;i<64;i++){
let old=d1(i);if(!(old>=mid&&old<mid+Y))continue;let a=at(i),b=at(i+1),d=day(a),db=day(b),n=Math.round(db-d),dusk=mod(i,4)<2,t0=d+frac(d,mid,dusk),t1=db+frac(db,mid,dusk);
let j0=idx(t0+U),j1=idx(t1+U),m=mod(j1-j0,28),m0=mod(idx(db+U)-idx(d+U),28),flag=m===n+1,flag0=m0===n+1;
hist[m-n]=(hist[m-n]??0)+1;midnightHist[m0-n]=(midnightHist[m0-n]??0)+1;midnightTrigger+=+flag0;midnightAgreement+=+(flag===flag0);
let phdiff=mod(mod(t1+U,T)-mod(t0+U,T),28);phaseFloatTrigger+=+(Math.abs(phdiff-n-1)<1e-8);
let seq=Array.from({length:m},(_,j)=>mod(j0+j,28)),tot=sum(seq.map(j=>V[j])),ref=primitive(t1+U)-primitive(t0+U),shape=M*(t1-t0)-lunar(t1+U)+lunar(t0+U)+(corr(t1)-corr(t0))/k;
let plainN=sum(Array.from({length:n},(_,j)=>V[mod(j0+j,28)])),sub=tot-(flag?V[27]:0);
all.push((sub-ref)*k);unconditional.push((tot-V[27]-ref)*k);correctionShape.push((sub-shape)*k);
if(flag){triggerCount++;if(!seq.includes(27))triggerNo27++;let remove27=seq.includes(27)?tot-V[27]:tot;
raw.push((tot-ref)*k);corrected.push((sub-ref)*k);drop27.push((remove27-ref)*k);dropLast.push((tot-V[seq.at(-1)]-ref)*k);nSeq.push((plainN-ref)*k);
triggerRecords.push({N,Rp,i,n,m,j0,j1,seq,includes27:seq.includes(27),tot,corrected:sub,integral:ref,shape,errRaw:(tot-ref)*k,errFixed:(sub-ref)*k});
}else{nonTriggerMinus.push((tot-V[27]-ref)*k);if(m!==n)other.push({N,Rp,i,n,m,j0,j1})}
}}
results[mode]={segments:sum(Object.values(hist)),hist,midnightHist,triggerCount,triggerNo27,midnightTrigger,midnightAgreement,phaseFloatTrigger,triggerStats:{raw:stat(raw),fixed:stat(corrected),remove27WhenPresent:stat(drop27),removeLast:stat(dropLast),firstN:stat(nSeq)},allStats:{conditional:stat(all),unconditional:stat(unconditional),conditionalVsContinuousShape:stat(correctionShape),nonTriggerUnconditional:stat(nonTriggerMinus)},other,triggerRecords};
}
return {scope:"actual V8; historical formula-based dates, GZ154 dawn/dusk approximation; 28 day discrete index and fractional integral reference; no original cumulative table; common boundary candidate not a recovered historical table index",active:{n:pairs.length,cross,bad,stats:Object.fromEntries(Object.entries(errs).map(([s,a])=>[s,stat(a)])),changedPairs:pairs.filter(x=>x.changed),pairs},special:results};
}
const fs=require('fs'),path=require('path');const records=JSON.parse(fs.readFileSync(path.join(__dirname,'GZ153_原定折限296事件274跨交实跑_chatgpt.json'),'utf8')).records;
console.log(JSON.stringify(run(R,records),null,2));
