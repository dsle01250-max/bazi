// Conditional ordinary-day probes. All identities and date floors exact BigInt; metrics float. Not a full historical calendar.
const run = ()=>{
const A=1242n,B=2263n,T=62356n,M=36677n,P=4n*A,H0=B*P,N=1008840n;
const v=[68,61,53,42,31,18,null,-7,-21,-34,-46,-55,-62,null,-66,-59,-50,-39,-29,-16,null,10,23,36,48,58,65,null],nodes=[0,123,234,331,408,464,496,505,492,454,391,307,207,94,-28,-148,-256,-347,-419,-471,-500,-505,-487,-446,-381,-293,-188,-70];
const pairs=v.flatMap((a,i)=>a!==null&&v[i+1]!=null&&a*v[i+1]>0?[i]:[]);
const abs=x=>x<0n?-x:x,sg=x=>x<0n?-1n:x>0n?1n:0n,mod=(a,b)=>(a%b+b)%b,fl=(a,b)=>(a-mod(a,b))/b,num=(a,b)=>Number(a)/Number(b);
const assert=(c,m)=>{if(!c)throw Error(m)};
const names=["localSigned","localByCumulativeSign","cumulative","duplicateLocal"];
const mk=()=>({valid:0,below:0,above:0,deltaSum:0,deltaMax:0,literalErrorSum:0,literalErrorMax:0,literalNonzero:0,signRuleErrorSum:0,signRuleNonzero:0,dateChangedFromFirst:0,wrongFinalDate:0,wrongFinalMinutesSum:0});
const grid=Object.fromEntries(names.map(k=>[k,mk()])),event=Object.fromEntries(names.map(k=>[k,mk()])),common={grid:0,events:0,shiftSignDisagreement:0,shiftSignDisagreementEvents:0,changedDates:0,duplicateChangedDates:0},q=(a,b,x,H)=>B*(2n*a*x*H+(a-b)*x*(H-x));
function sample(i,R,H,t,stats){
 const a=BigInt(v[i]),b=BigInt(v[i+1]),node=BigInt(nodes[i]),D=2n*A*H*H,f=q(a,b,R,H),C=node*D+f;
 const L=H*D*B*A,X=R*(L/H);
 const shifts={localSigned:-f*H*A,localByCumulativeSign:-sg(C)*abs(f)*H*A,cumulative:-C*H*A,duplicateLocal:-f*H*B};
 const E=2n*A*L*L,fx=q(a,b,X,L);assert(fx*D===f*E,"scale");let validAll=true,dates={};
 if(shifts.localSigned!==shifts.localByCumulativeSign){if(t===null)common.shiftSignDisagreement++;else common.shiftSignDisagreementEvents++;}
 for(const k of names){
  const Y=X+shifts[k],s=stats[k];if(Y<0n||Y>L){s[Y<0n?"below":"above"]++;validAll=false;continue;}
  const fy=q(a,b,Y,L),delta=fy-fx,sec=2n*a*L+(a-b)*(L-X-Y);
  assert(delta===B*(Y-X)*sec,"secant");
  const d=abs(abs(a)-abs(b)),growing=abs(a)<abs(b),lit=B*(Y-X)*(sec+(growing?2n*sg(a)*d*L:0n));
  const signRule=-sg(C)*abs(delta);
  const e=num(abs(lit-delta),E),err=num(abs(signRule-delta),E),dval=num(abs(delta),E);
  s.valid++;s.deltaSum+=dval;s.deltaMax=Math.max(s.deltaMax,dval);s.literalErrorSum+=e;s.literalErrorMax=Math.max(s.literalErrorMax,e);if(lit!==delta)s.literalNonzero++;s.signRuleErrorSum+=err;if(signRule!==delta)s.signRuleNonzero++;
  if(t!==null){
    const c0=node*E+fx,c1=node*E+fy;
    const first=fl(t*E-P*c0,B*P*E),correct=fl(t*E-P*c1,B*P*E),wrong=fl(t*E-4n*B*c1,B*P*E);
    if(first!==correct)s.dateChangedFromFirst++;if(wrong!==correct)s.wrongFinalDate++;
    s.wrongFinalMinutesSum+=num(abs(c1)*(B-A),A*B*E)*1440;
    dates[k]=correct;
  }
 }
 if(validAll){if(t===null)common.grid++;else{common.events++;if(dates.localSigned!==dates.localByCumulativeSign)common.changedDates++;if(dates.localSigned!==dates.duplicateLocal)common.duplicateChangedDates++;}}
}
for(const i of pairs)for(let r=0n;r<=B;r++)sample(i,r,B,null,grid);
const am=N*8361n/676n,base=am*M,period=T*P;let mask=[0,0,0,0];
for(let j=0;j<6440;j++){let t=(4n*base+BigInt(j)*M)*B,phase=mod(t,period),i=Number(phase/H0);if(!pairs.includes(i))continue;mask[j%4]++;sample(i,phase%H0,H0,t,event);}
function finish(o){for(const s of Object.values(o)){for(const k of ["deltaSum","literalErrorSum","signRuleErrorSum","wrongFinalMinutesSum"])s[k.replace("Sum","MAE")]=s[k]/s.valid;}}
finish(grid);finish(event);
return {pairDays:pairs.map(i=>i+1),gridCount:pairs.length*(Number(B)+1),mask,grid,event,common,endpointResiduals:pairs.map(i=>({day:i+1,residual:(nodes[i+1]-nodes[i])-v[i]*Number(B)/Number(A)}))};
};
console.log(JSON.stringify(run(),null,2));
