// P481L8F2u: synthetic grid, not historical eclipse prediction; executed V8 core.
function run(){
 const U=8400,P=2480570000,J=2285826512,D=97371744,H=1142913256,F=1045541512;
 if(P-J!==2*D||J!==2*H||H-D!==F)throw Error("cycle");
 const mag=x=>x<0||x>8700?0:x<=2640?x/176:15-(x-2640)/404;
 const nodes=[0,176,1320,2464,2640,3044,5670,8296,8700].map(x=>({x,m:mag(x),minutes:mag(x)*18/15*14.4}));
 const rates=[60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60];
 const year=3068055/U,terms=rates.map(r=>year/24-100*r/U);
 const k=[0];for(const t of terms)k.push(k.at(-1)+t);
 const leaks=[27+40/84,27+29/84,26+74/84,26+10/84,25+9/84,23+74/84,22.5,21+10/84,19+75/84,18+74/84,18+10/84,17+55/84,17+44/84];
 const lk=leaks.concat(leaks.slice(1,12).reverse(),leaks[0]);
 const arr=[];for(let i=0;i<24;i++)for(let f of [0,.5]){
  const t=k[i]+f*terms[i],sol=i<12?0:k[12],next=i<12?k[12]:year;
  const dist=Math.min(t-sol,next-t),qRaw=Math.max(0,2350-26*dist),qEnd=i<6?2350*(1-t/k[6]):i<12?2350*(t-k[6])/(k[12]-k[6]):i<18?2350*(1-(t-k[12])/(k[18]-k[12])):2350*(t-k[18])/(year-k[18]);
  const B=i<3?Math.min(94.5,2.1*(t-k[0])):i<9?94.5:i<12?Math.min(94.5,2.1*(k[12]-t)):i<15?Math.min(94.5,2.1*(t-k[12])):i<21?94.5:Math.min(94.5,2.1*(year-t));
  const add=[51,34,17][i]??(i>=22?(i-21)*17:0);
  const halfDay=47.5-(lk[i]+f*(lk[i+1]-lk[i])); // sunrise=leak+2.5; noon distance=47.5-leak
  arr.push({i,f,t,qRaw,qEnd,B,add,halfDay});
 }
 const s={cases:0,correctedDaylight:0,prestrict:0,branches:{},maxClockShiftMin:0,maxAdd:0,maxGasGap:0,peakCheck:0},ex=[];
 const branch=(name)=>s.branches[name]??={n:0,eclipse:0,flip:0,flipAccepted:0,full:0,sumM:0,contactChecks:0};
 for(const a of arr)for(let tau of [-1,-.5,0,.5,1])for(let side of [-1,1])for(let x=0;x<=12000;x+=100){
  // Synthetic signed distance, side +1 yin; negative yang; morning/afternoon in ke.
  const u=tau*a.halfDay,rawTime=4200+u*84,timeDiff=147/a.halfDay,
  delta=u<0?-(4200-rawTime)*timeDiff/84:2*(rawTime-4200)*timeDiff/84,
  peak=(rawTime+delta-4200)/84;
  const isDay=Math.abs(peak)<=a.halfDay+1e-9;
  s.cases++;s.correctedDaylight+=+isDay;s.prestrict+=+(side===1&&x<=D/10000);s.maxClockShiftMin=Math.max(s.maxClockShiftMin,Math.abs(delta)/U*1440);s.maxGasGap=Math.max(s.maxGasGap,Math.abs(a.qRaw-a.qEnd));
  const seasonSign=a.i>=6&&a.i<18?1:-1,halfSign=a.i<12?1:-1;
  for(const [qname,q] of [["daily26",a.qRaw],["anchored",a.qEnd]])for(const [an,sgn] of [["Tang",-1],["Korea",1]])for(const [clock,p] of [["mean",u],["corrected",peak]]){
   const gas=seasonSign*q*(1-Math.abs(p)/a.halfDay),ke=halfSign*a.B*p,extra=sgn*a.add*Math.max(0,p),shift=gas+ke+extra,z=side*x+shift;
   s.maxAdd=Math.max(s.maxAdd,Math.abs(extra));
   const flip=side*z<0,mm=mag(z),g=branch(qname+"/"+an+"/"+clock);g.n++;g.flip+=+flip;g.eclipse+=+(mm>0);g.flipAccepted+=+(flip&&mm>0);g.full+=+(Math.abs(mm-15)<1e-10);g.sumM+=mm;
   if(mm>0){const duration=mm*18/15,first=p-duration/2,last=p+duration/2;if(Math.abs((last-first)-duration)>1e-10)throw Error("contact");g.contactChecks++;}
   if(qname==="anchored"&&clock==="corrected"&&an==="Tang"){
    const zz=side*x+gas+ke+a.add*Math.max(0,p);
    if((mm>0)!==(mag(zz)>0)&&ex.length<8)ex.push({i:a.i,f:a.f,tau,side,x,zTang:z,zKorea:zz,magTang:mm,magKorea:mag(zz)});
   }
  }
 }
 // paired branch sensitivity using exact same grid
 const compare={sign:0,gas:0,clock:0};
 for(const a of arr)for(let tau of [-1,-.5,0,.5,1])for(let side of [-1,1])for(let x=0;x<=12000;x+=100){
 const u=tau*a.halfDay,p=u+(u<0?u:2*u)*(147/a.halfDay)/84,seasonSign=a.i>=6&&a.i<18?1:-1,halfSign=a.i<12?1:-1;
 const calc=(q,sg,pp)=>mag(side*x+seasonSign*q*(1-Math.abs(pp)/a.halfDay)+halfSign*a.B*pp+sg*a.add*Math.max(0,pp))>0;
 const b=calc(a.qEnd,-1,p);
 compare.sign+=+(b!==calc(a.qEnd,1,p));compare.gas+=+(b!==calc(a.qRaw,-1,p));compare.clock+=+(b!==calc(a.qEnd,-1,u));
 }
 return {cycles:{P:P/1e4/U,J:J/1e4/U,D:D/1e4/U,F:F/1e4/U,lunarClosure:D/10000-(2147+15*506)},nodes,terms,arr,s,compare,examples:ex};
}
console.log(JSON.stringify(run(),null,2));
