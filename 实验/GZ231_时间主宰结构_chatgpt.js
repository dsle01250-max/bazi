function run(){
const sum=a=>a.reduce((s,x)=>s+x,0),mod=(x,m)=>((x%m)+m)%m;
const V=[15,8,20,25,19,20,8,15,12,27,30,12],D=[6,10,7,18,16,19,17,7,20],F=[10,8,13,9,11,12,7,3,2];
const labels=["白羊","金牛","双子","巨蟹","狮子","处女","天秤","天蝎","人马","摩羯","宝瓶","双鱼"];
let norm=0,raw=0,n=0;for(let j=0;j<360;j++)for(let dir of [-1,1])for(let w of D){let q=dir===1?720-(2*j+1):2*j+1;n++;if((10*q)*w==w*q*10)norm++;if(10*q===w*q)raw++;}
let checks={n:0,branch120:0,stem120:0,both120:0,both600:0};
for(let s=0;s<60;s++)for(let d of [-1,1]){checks.n++;let at=k=>mod(s+d*k,60);checks.branch120+=Number(at(12)%12===s%12);checks.stem120+=Number(at(12)%10===s%10);checks.both120+=Number(at(12)===s);checks.both600+=Number(at(60)===s);}
let sub=D.map(w=>D.map(v=>w*v));let rowChecks=sub.map((r,i)=>sum(r)===120*D[i]);let minors=V.map((w,i)=>({sign:labels[i],parentMonths:12*w,childCircuitMonths:sum(V),exceeds:12*w>sum(V)}));
return {periodSums:{Valens:sum(V),Vimshottari:sum(D),Firdaria:sum(F)},firstResidual:{samples:n,normalizedMatches:norm,absoluteMatches:raw,method:"360 midpoints in ideal normalized interval; equal fractions, nine weights, two directions; rational cross multiplication, tautology conditional on chosen fractions"},dayun:checks,dashaSubperiodNumeratorsDen120:sub,dashaRowsClose:rowChecks.filter(Boolean).length,firdariaSevenEqual:F.slice(0,7).map(w=>({parentYears:w,childYearsNumerator:w,denominator:7})),valens:minors,valensExample:{parentYears:15,firstChildMonths:15,dashaEqualParentChildYears:"15*6/120=3/4",firdariaEqualParentChildYears:"15/7",note:"15-year artificial common parent comparison, not an actual Firdaria or Vimshottari major period"},dayunTextExample:{doubleHours:63,idealDays:630,idealMonths:21,idealYears:"7/4"},E5:"OPEN",CI:"NOT_RUN"};
}
console.log(JSON.stringify(run(),null,2));
