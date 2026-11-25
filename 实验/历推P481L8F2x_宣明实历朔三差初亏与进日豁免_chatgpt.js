// P481L8F2x: actual calendar-derived conjunctions, not observed eclipse catalogue. V8 executed, CLI NOT_RUN.
// P481L8F2w. Frozen F2v core with separate almanac dates; V8 executed, CLI independently NOT_RUN.
// P481L8F2v: standalone BigInt epoch and mean-phase replay. V8 executed; CLI not independently run.
function run(){
const U=8400n,S=40000n,Y=3068055n*S,P=248057n*S,J=2285826512n*4n,A=23145819n*400n,N=7070138n,D=(P-J)/2n,DAY=U*S;
const mod=(a,b)=>((a%b)+b)%b,div=(a,b)=>(a-mod(a,b))/b,num=a=>Number(a)/Number(DAY);
const epoch=N*Y,offset=2021279n-div(epoch,DAY);
const yr=n=>{let w=n*Y,k=div(w,P),r=mod(w,P);if(r!==mod(n*91371n,248057n)*S)throw Error("intercalation");return {w,k,r};};
const basic=[N,N-8n,N-1n,N+1n].map(n=>{let {w,k,r}=yr(n);return {n:String(n),year:Number(n%60n),winterDay:Number(div(w,DAY)%60n),winterKe:num(mod(w,DAY))*100,k:String(k),rem:Number(r/S),newDay:Number(div(k*P,DAY)%60n),newFrac:num(mod(k*P,DAY))};});
const rates=[60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60];
let K=[0n];for(let r of rates)K.push(K.at(-1)+Y/24n-BigInt(r)*100n*S);if(K.at(-1)!==Y)throw Error("year");
const C=[0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,-449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0];
const a1=[0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646],a2=[0,830,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646];
const r1=[830,726,606,471,337,202,46,-82,-224,-366,-509,-643,-748,-646],r2=[830,726,598,464,329,195,46,-82,-225,-366,-501,-628,-740,-646];
const residual=(a,r)=>a.map((v,i)=>(a[i+1]??0)-v-r[i]);const old=a2.slice();old[8]=3006;const korea=old.slice();korea[1]=820;
const mtable=ar=>{let out=[];for(let side=0;side<2;side++){const h=side?A/2n:0n,v=side?ar:a1,sign=side?-1n:1n;for(let i=0;i<v.length;i++)out.push([h+BigInt(i)*DAY,BigInt(v[i])*S*sign]);out.push([h+A/4n,BigInt(v[6]+53)*S*sign]);}out.push([A,0n]);return out.sort((a,b)=>a[0]<b[0]?-1:1);};
const mt=mtable(a2),mo=mtable(old);
const lerp=(table,x)=>{let i=0;while(i<table.length-2&&x>=table[i+1][0])i++;let [l,a]=table[i],[h,b]=table[i+1];return a+(b-a)*(x-l)/(h-l);};
const solar=K.map((v,i)=>[v,BigInt(C[i])*S]),start=yr(N).k,end=yr(N+71n).k;
const phase=Array.from({length:4},()=>({n:0,early:0,same:0,late:0,oldDayDiff:0,oldMaxMinutes:0}));
let gates={new:{n:0,near:0,yin:0,mean:0,diff:0},full:{n:0,near:0,yin:0,mean:0,diff:0}},checks={year:0,month:0,phase:0,anomaly:0,join:0},months=[],examples=[];
for(let i=0n;i<71n;i++){const {k,w,r}=yr(N+i),yy=yr(N+i+1n);checks.year++;months.push(Number(yy.k-k));if(w-r!==k*P)throw Error("year month");}
const ng=z=>{let p=mod(z,J/2n);return p<=D||p>=J/2n-D;};
for(let k=start;k<end;k++){checks.month++;for(let q=0;q<4;q++){const t=k*P+BigInt(q)*P/4n,sm=lerp(solar,mod(t,Y)),lm=lerp(mt,mod(t,A)),lo=lerp(mo,mod(t,A)),dt=t+sm+lm,oldT=t+sm+lo;const g=phase[q];g.n++;const diff=div(dt,DAY)-div(t,DAY);g[diff<0n?"early":diff>0n?"late":"same"]++;g.oldDayDiff+=+(div(dt,DAY)!==div(oldT,DAY));g.oldMaxMinutes=Math.max(g.oldMaxMinutes,Math.abs(num(lm-lo))*1440);checks.phase++;if(mod(t+P,A)!==mod(mod(t,A)+(P-A),A))throw Error("anomaly");checks.anomaly++;
if(q===0||q===2){const z=mod(t,J),zz=mod(t+sm+lm*202n/2573n,J),g=gates[q===0?"new":"full"];const gm=ng(z)&&(q===2||z>J/2n),gf=ng(zz)&&(q===2||zz>J/2n);g.n++;g.near+=+ng(zz);g.yin+=+gf;g.mean+=+gm;g.diff+=+(gm!==gf);if(mod(z+P,J)!==mod(t+P,J))throw Error("join");checks.join++;if(gm!==gf&&examples.length<6)examples.push({k:String(k),q,jdn:String(div(dt,DAY)+offset),mean:num(z),corrected:num(zz)});}
}}

const rawL=[[27,40],[27,29],[26,74],[26,10],[25,9],[23,74],[22,42],[22,10],[19,75],[18,74],[18,10],[17,55],[17,44],[17,55],[18,10],[18,74],[19,75],[21,10],[22,42],[23,74],[25,9],[26,10],[26,74],[27,29],[27,40]].map(([a,b])=>BigInt(a*84+b)*S);
const mirL=rawL.slice();mirL[7]=mirL[17];
const Ltable=K.map((v,i)=>[v,rawL[i]]),Mtable=K.map((v,i)=>[v,mirL[i]]);
const mods=["civil","tang","korea","tangStrict","tangBoth","koreaStrict","koreaBoth","tangMirror","koreaMirror","tangReverse","koreaReverse"];
const data=[],dawn=[0,1,2,3].map(()=>({n:0,retro:0,mirrorDiff:0,fixed6Diff:0,extraMoon:0,moonCandidates:0}));
const solarGate={strict:0,both:0,strictLateTang:0,bothLateTang:0,strictLateKorea:0,bothLateKorea:0};
function labels(k,q,record=true){
 const t=k*P+BigInt(q)*P/4n,sm=lerp(solar,mod(t,Y)),lm=lerp(mt,mod(t,A)),dt=t+sm+lm,day=div(dt,DAY),f=mod(dt,DAY),season=mod(day*DAY,Y);
 const L=lerp(Ltable,season),M=lerp(Mtable,season),summer=season>=K[6]&&season<K[18],cut=(divisor,leak,sign=1n)=>DAY*3n/4n-(summer?sign*(1890n*S-leak)/divisor:0n);
 const z=mod(t+sm+lm*202n/2573n,J),p=mod(z,J/2n),near=p<=D||p>=J/2n-D,strict=near&&z>J/2n;
 const lateT=f>=cut(5n,L),lateK=f>=cut(3n,L),ret=f<L,x=p<J/2n-p?p:J/2n-p;
 let out={k:String(k),day,dt,f,L,M,near,strict,lateT,lateK,ret,labels:{civil:day,tang:day+BigInt(lateT),korea:day+BigInt(lateK),tangStrict:day+BigInt(lateT&&!strict),tangBoth:day+BigInt(lateT&&!near),koreaStrict:day+BigInt(lateK&&!strict),koreaBoth:day+BigInt(lateK&&!near),tangMirror:day+BigInt(f>=cut(5n,M)),koreaMirror:day+BigInt(f>=cut(3n,M)),tangReverse:day+BigInt(f>=cut(5n,L,-1n)),koreaReverse:day+BigInt(f>=cut(3n,L,-1n))}};
 if(record&&q!==0&&k>=start&&k<end){let g=dawn[q];g.n++;g.retro+=+ret;g.mirrorDiff+=+(ret!==(f<M));g.fixed6Diff+=+(ret!==(f<DAY/4n));if(q===2&&near){g.moonCandidates++;const mag=x<=2147n*S?15:Math.max(0,Number(D-x)/Number(506n*S));const use=20*mag/15+.5*(+(x<=1435n*S)+ +(x<=712n*S));const onset=dt-BigInt(Math.round(use*Number(DAY)/200));g.extraMoon+=+(!ret&&onset<day*DAY+L);}}
 return out;
}
for(let k=start-2n;k<=end+2n;k++){const v=labels(k,0);data.push(v);if(k>=start&&k<end){solarGate.strict+=+v.strict;solarGate.both+=+v.near;solarGate.strictLateTang+=+(v.strict&&v.lateT);solarGate.bothLateTang+=+(v.near&&v.lateT);solarGate.strictLateKorea+=+(v.strict&&v.lateK);solarGate.bothLateKorea+=+(v.near&&v.lateK);for(let q=1;q<4;q++)labels(k,q);}}
const summaries={},details={},samples=[];
for(const mode of mods){
 const dates=data.map(v=>v.labels[mode]),base=data.map(v=>v.day),lens={29:0,30:0,other:0},odd=[],adv=data.filter((v,i)=>BigInt(v.k)>=start&&BigInt(v.k)<end&&dates[i]!==base[i]).length;
 let runMax={big:0,small:0},last=0,run=0;
 for(let i=0;i<dates.length-1;i++){if(BigInt(data[i].k)<start||BigInt(data[i].k)>=end)continue;let n=Number(dates[i+1]-dates[i]);lens[n===29||n===30?n:"other"]++;if(n!==29&&n!==30)odd.push({k:data[i].k,n});run=n===last?run+1:1;last=n;if(n===29)runMax.small=Math.max(runMax.small,run);if(n===30)runMax.big=Math.max(runMax.big,run);}
 for(const gas of ["mean","def"])for(const semantics of ["civil","instant"]){
  const starts=semantics==="civil"?dates:data.map(v=>v.dt);
  const index=t=>{let q=semantics==="civil"?div(t,DAY):t;let i=0;while(i+1<starts.length&&starts[i+1]<=q)i++;return i;};
  let stat={years:0,leap:0,empty12:0,empty13Multi:0,empty13None:0,oddYear:0,unlabelled:0},lab={};
  for(let n=N;n<N+71n;n++){
   let w=n*Y,ia=index(w),ib=index(w+Y),len=ib-ia;stat.years++;if(len!==12&&len!==13){stat.oddYear++;continue;}
   let hit=Array(len).fill(0);
   for(let i=0;i<12;i++){const z=w+(gas==="mean"?Y*BigInt(i)/12n:K[2*i]);const ix=index(z);if(ix>=ia&&ix<ib)hit[ix-ia]++;}
   let empty=hit.map((v,i)=>v===0?i:-1).filter(i=>i>=0),leap=-1;if(len===13){stat.leap++;if(empty.length===0)stat.empty13None++;if(empty.length>1)stat.empty13Multi++;leap=empty.find(i=>i>0)??-1;}else if(empty.length)stat.empty12++;
   let m=11;for(let i=0;i<len;i++){if(i>0&&i!==leap)m=m%12+1;lab[data[ia+i].k]=m+(i===leap?"L":"");}
  }
  const key=mode+"/"+gas+"/"+semantics;details[key]=lab;summaries[key]={...stat};
 }
 summaries[mode]={adv,lens,runMax,odd};
}
const cmpLabels={},baseline=details["civil/mean/civil"];
for(const [key,lab] of Object.entries(details)){let n=0,diff=0,missing=0;for(const k of Object.keys(baseline)){if(!(k in lab)){missing++;continue;}n++;diff+=+(lab[k]!==baseline[k]);}cmpLabels[key]={n,diff,missing};}
const paired={late:0,mirrorT:0,mirrorK:0,reverseT:0,reverseK:0,monthLen:0,monthName:0};for(let i=0;i<data.length-1;i++){let v=data[i];if(BigInt(v.k)<start||BigInt(v.k)>=end)continue;paired.late+=+(v.labels.tang!==v.labels.korea);paired.mirrorT+=+(v.labels.tang!==v.labels.tangMirror);paired.mirrorK+=+(v.labels.korea!==v.labels.koreaMirror);paired.reverseT+=+(v.labels.tang!==v.labels.tangReverse);paired.reverseK+=+(v.labels.korea!==v.labels.koreaReverse);paired.monthLen+=+(data[i+1].labels.tang-v.labels.tang!==data[i+1].labels.korea-v.labels.korea);if(details["tang/mean/civil"][v.k]&&details["korea/mean/civil"][v.k])paired.monthName+=+(details["tang/mean/civil"][v.k]!==details["korea/mean/civil"][v.k]);if(v.lateT!==v.lateK)samples.push({k:v.k,jdn:String(v.day+offset),time:num(v.f)*24,dawn:num(v.L)*24,tang:v.lateT,korea:v.lateK});}
const extra={summaries,cmpLabels,paired,solarGate,dawn,samples};
if(paired.late!==1||paired.monthLen!==2||summaries.tang.adv!==224||summaries.korea.adv!==225||dawn[2].extraMoon!==5)throw Error("F2w regression");


const X={n:0,branches:{},events:[],pair:{},moon:{n:0,ordinary:0,extraAny:0,extraNight:0,extraNightCorrected:0}};
const modes=[];
for(const gas of ["daily","anchor"])for(const addsign of [-1,1])for(const clock of ["mean","peak"])for(const scope of ["strict","near","all"])modes.push({gas,addsign,clock,scope,key:[gas,addsign,clock,scope].join("/")});
const Kd=K.map(num),Yd=num(Y);
function compute(v,q=0){
 const k=BigInt(v.k),t=k*P+BigInt(q)*P/4n,sm=lerp(solar,mod(t,Y)),lm=lerp(mt,mod(t,A)),z=mod(t+sm+lm*202n/2573n,J),p=mod(z,J/2n),xx=p<J/2n-p?p:J/2n-p,x=Number(xx)/Number(S),side=z>J/2n?1:-1;
 const d=num(mod(v.day*DAY,Y)),u=num(v.f)*100-50,L=47.5-num(v.L)*100;
 let i=0;while(i<23&&d>=Kd[i+1])i++;
 const d0=i<12?Kd[0]:Kd[12],d1=i<12?Kd[12]:Yd,dst=Math.min(d-d0,d1-d),quarter=Math.floor(i/6),a=Kd[quarter*6],b=Kd[(quarter+1)*6],r=(d-a)/(b-a);
 const daily=Math.max(0,2350-26*dst),anchor=2350*(quarter%2?r:1-r);
 const B=i<3||i>=12&&i<15?Math.min(94.5,2.1*(d-d0)):i>=9&&i<12||i>=21?Math.min(94.5,2.1*(d1-d)):94.5;
 const add=[51,34,17][i]??(i>=22?(i-21)*17:0);
 const peak=u+(u<0?u:2*u)*147/L/84;
 const ap=mod(t,A),h=ap>=A/2n?1:0,idx=Math.min(13,Number(div(ap-(h?A/2n:0n),DAY))),rr=(h?-1:1)*(h?r2:r1)[idx];
 const sgn=i>=6&&i<18?1:-1,ks=i<12?1:-1;
 return {x,side,u,L,d,i,daily,anchor,B,add,peak,rr,sgn,ks};
}
const mag=x=>x<=0||x>=8700?0:x<=2640?x/176:15-(x-2640)/404;
function calc(v,c,m){
 const u=m.clock==="peak"?c.peak:c.u;
 const y=c.side*c.x+c.sgn*c[m.gas]*(1-Math.abs(u)/c.L)+c.ks*c.B*u+m.addsign*c.add*Math.max(0,u);
 const pass=m.scope==="all"||m.scope==="near"&&v.near||m.scope==="strict"&&v.strict;
 const M=pass?mag(y):0,dur=M*18/15,durC=dur*(1+c.rr/8400),on=u-durC/2,off=u+durC/2;
 const onset=M>0&&on>=-c.L&&on<=c.L,overlap=M>0&&off>=-c.L&&on<=c.L,peakVisible=M>0&&Math.abs(u)<=c.L;
 return {M,y,on,off,onset,overlap,peakVisible,flip:c.side*y<0};
}
for(const v of data){const k=BigInt(v.k),c=compute(v),inside=k>=start&&k<end;
 if(inside){X.n++;X.events.push({k:v.k,jdn:Number(v.day+offset),c,near:v.near,strict:v.strict,lateT:v.lateT,lateK:v.lateK,branches:{}});}
 for(const m of modes){const r=calc(v,c,m),g=X.branches[m.key]??={n:0,positive:0,onset:0,overlap:0,peak:0,lateT:0,lateK:0,overlapLateT:0,overlapLateK:0,flipPositive:0,outsideNear:0,outsideStrict:0,lateOutsideNear:0,monthT:{},monthK:{}};
 v.labels["xT/"+m.key]=v.day+BigInt(v.lateT&&!r.onset);v.labels["xK/"+m.key]=v.day+BigInt(v.lateK&&!r.onset);
 if(!inside)continue;
 g.n++;g.positive+=+(r.M>0);g.onset+=+r.onset;g.overlap+=+r.overlap;g.peak+=+r.peakVisible;g.lateT+=+(r.onset&&v.lateT);g.lateK+=+(r.onset&&v.lateK);g.overlapLateT+=+(r.overlap&&v.lateT);g.overlapLateK+=+(r.overlap&&v.lateK);g.flipPositive+=+(r.flip&&r.M>0);g.outsideNear+=+(r.M>0&&!v.near);g.outsideStrict+=+(r.M>0&&!v.strict);g.lateOutsideNear+=+(r.onset&&v.lateT&&!v.near);
 X.events.at(-1).branches[m.key]={M:r.M,onset:r.onset,overlap:r.overlap,y:r.y,on:r.on,off:r.off};
 }
 if(inside){let w=labels(k,2,false),m=compute(w,2);if(w.near){const M=m.x<=2147?15:Math.max(0,(Number(D)/Number(S)-m.x)/506),dur=20*M/15+.5*(+(m.x<=1435)+ +(m.x<=712)),on=m.u-dur/2,onC=m.u-dur*(1+m.rr/8400)/2,dawnKe=num(w.L)*100-50;const night=o=>o< -m.L||o>m.L;
 X.moon.n++;X.moon.ordinary+=+w.ret;X.moon.extraAny+=+(!w.ret&&on<dawnKe);X.moon.extraNight+=+(!w.ret&&on<dawnKe&&night(on));X.moon.extraNightCorrected+=+(!w.ret&&onC<dawnKe&&night(onC));}}
}
for(const m of modes){let g=X.branches[m.key];for(const ver of ["T","K"]){const key="x"+ver+"/"+m.key,stat={advanced:0,l29:0,l30:0,other:0,labelsDiff:0,missing:0,empty12:0,leap:0},starts=data.map(v=>v.labels[key]);let baseLab=details[(ver==="T"?"tang":"korea")+"/mean/civil"];
 for(let i=0;i<data.length-1;i++){if(BigInt(data[i].k)<start||BigInt(data[i].k)>=end)continue;stat.advanced+=+(starts[i]!==data[i].day);const len=Number(starts[i+1]-starts[i]);stat[len===29?"l29":len===30?"l30":"other"]++;}
 const index=t=>{let q=div(t,DAY),i=0;while(i+1<starts.length&&starts[i+1]<=q)i++;return i;};
 let lab={};for(let n=N;n<N+71n;n++){let w=n*Y,ia=index(w),ib=index(w+Y),len=ib-ia,hit=Array(len).fill(0);for(let j=0;j<12;j++){let ix=index(w+Y*BigInt(j)/12n);if(ix>=ia&&ix<ib)hit[ix-ia]++;}let empty=hit.map((x,j)=>x===0?j:-1).filter(j=>j>=0),leap=len===13?(empty.find(j=>j>0)??-1):-1;stat.leap+=+(len===13);stat.empty12+=+(len===12&&empty.length>0);let mm=11;for(let j=0;j<len;j++){if(j>0&&j!==leap)mm=mm%12+1;lab[data[ia+j].k]=mm+(j===leap?"L":"");}}
 for(let k of Object.keys(baseLab)){if(!(k in lab))stat.missing++;else stat.labelsDiff+=+(lab[k]!==baseLab[k]);}g["month"+ver]=stat;}}
const bkey="anchor/-1/peak/all";for(const key of modes.map(m=>m.key)){let s={positive:0,onset:0,overlap:0};for(const e of X.events){let a=e.branches[bkey],b=e.branches[key];s.positive+=+((a.M>0)!==(b.M>0));s.onset+=+(a.onset!==b.onset);s.overlap+=+(a.overlap!==b.overlap);}X.pair[key]=s;}
const b=X.branches[bkey];if(X.n!==878||X.moon.n!==151||dawn[2].n!==878||dawn[2].retro!==215||dawn[2].extraMoon!==5||b.positive!==66||b.onset!==29||b.lateT!==2)throw Error("F2x regression");

const result={X,extra,basic,anchor:{winterJDN:2021279,offset:String(offset),winterFraction:num(mod(epoch,DAY)),firstNewJDN:String(div(start*P,DAY)+offset)},constants:{Y:num(Y),P:num(P),A:num(A),J:num(J),D:num(D),chapterLeap:Number((Y-12n*P)/S)},residuals:{forward:residual(a1,r1),retro:residual(a2,r2),old:residual(old,r2),korea:residual(korea,r2)},counts:{months:Number(end-start),years:months.length,leap:months.filter(x=>x===13).length,months12:months.filter(x=>x===12).length},phase,gates,checks,examples};if(result.counts.months!==878||checks.phase!==3512||gates.new.yin!==77||gates.full.yin!==151||result.residuals.retro.some(Boolean))throw Error("regression");return result;
}
console.log(JSON.stringify(run(),null,2));
