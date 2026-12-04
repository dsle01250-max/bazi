import {readFileSync} from 'node:fs';
function run(old){
 const Y=3068055,D=8400,E=44055,U=D*8,Q=Y/3,q=Q-15*U,H=U-q,mod=(a,b)=>((a%b)+b)%b;
 const inc=(o,k)=>o[k]=(o[k]||0)+1;
 const h={nativeCount:{},setEqual:0,offsetDifference:{},exactBoundary:0,outside:0,soilValid:{},qiValid:{},phaseMismatch:0,yearMismatch:0};
 const rows=[],exceptions=[];
 for(let p=0;p<D;p++){
  const dates=[],cells=[],end=Math.floor((p*8+24*Q)/U);
  for(let k=0;k<24;k++){
   const v=p*8+k*Q,d=Math.floor(v/U),u=mod(v,U);
   if(u<H)continue;
   const numerator=Y-45*u,a=Math.floor(numerator/E),r=numerator%E,m=d+a;
   const expected=d+Math.ceil(15*(U-u)/q);
   inc(h.offsetDifference,m-expected);if(r===0)h.exactBoundary++;
   if(m>=Math.floor((v+Q)/U))h.outside++;
   dates.push(m);cells.push([k,d,u,a,r,m,expected]);
  }
  inc(h.nativeCount,dates.length);const prev=old.phaseRows[p][1];
  const equal=JSON.stringify(dates)===JSON.stringify(prev);
  if(equal)h.setEqual++;else{h.phaseMismatch++;exceptions.push({p,dates,prev,cells:cells.filter(x=>x[5]!==x[6])})}
  const inYear=dates.filter(x=>x>=0&&x<end);if(inYear.length!==end-360)h.yearMismatch++;
  for(let k=0;k<24;k++){const a=Math.floor((p*8+k*Q)/U),b=Math.floor((p*8+(k+1)*Q)/U);inc(h.qiValid,b-a-dates.filter(x=>x>=a&&x<b).length)}
  for(let s=0;s<4;s++){const [a,,b]=old.phaseRows[p][6].slice(s*3,s*3+3);inc(h.soilValid,b-a-dates.filter(x=>x>=a&&x<b).length)}
  rows.push([dates,cells]);
 }
 const jdn=(y,m,d)=>{const a=Math.floor((14-m)/12),yy=y+4800-a,mm=m+12*a-3;return d+Math.floor((153*mm+2)/5)+365*yy+Math.floor(yy/4)-32083};
 const target=jdn(1172,6,16),year=1172,n=7070138+year-822,w=mod(n*Y,60*D),anchorNear=jdn(1171,12,15),anchor=Array.from({length:61},(_,i)=>anchorNear-30+i).find(x=>mod(x+49,60)===Math.floor(w/D));
 const historical=[];for(let k=0;k<24;k++){let v=w*8+k*Q,s=Math.floor(v/U),u=v%U;if(u>=H){const a=Math.floor((Y-45*u)/E),day=anchor+s-Math.floor(w/D)+a;historical.push({k,s,u,a,day,residual:day-target,shiftedResidual:day+1-target})}}
 const assertions={constants:Q===1022685&&q===14685&&H===52515&&E===3*q&&Y===360*D+E,allPhases:rows.length===8400,gate:rows.every(x=>x[1].every(c=>c[2]>=H)),offsetScope:rows.every(x=>x[1].every(c=>c[3]>=1&&c[3]<=16)),onlyExactOffsetDiff:rows.every(x=>x[1].every(c=>c[5]===c[6]||c[4]===0&&c[5]===c[6]+1)),oldCount:old.phaseRows.length===8400,epoch:Math.floor(w/D)===24&&anchor===2149115,holdout:historical.some(x=>x.residual===-1)&&!historical.some(x=>x.residual===0)};
 return {scope:"Goryeosa native arithmetic, equal threshold inclusive, floor quotient, initial day suanwai treated as zero offset. Phase test common qi anchor (GZ627 Lichun rank zero) not actual historical years; positive-control historical diary date secondary citation; nearest matching ganzhi winter-solstice civil anchor is conditional, not independent historical solstice record.",constants:{Y,D,E,U,Q,q,H},h,columns:["nativeDates","cells[k,qiDay,uEighths,offset,remainder,day,ceilCandidate]"],rows,exceptions,historical:{year,n,w,anchorNear,anchor,target,days:historical},assertions};
}
const out=run(JSON.parse(readFileSync(new URL('../原始证据/GZ627_宣明没日有效计数与九日格实际输出_chatgpt.json',import.meta.url),'utf8')));if(!Object.values(out.assertions).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out));
