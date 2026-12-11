// IR061: IR059 producer frozen prefix, blob 459f480fa8124fc1c53af4c04d29b683b051da5e; executed twice in V8; CLI wrapper for reproduction.
const result=(()=>{
// IR059: Yuanjia native calendar, Song shu 13 lines 114–250; institutional contrast vol12 599–602.
// Ordinary lunar anomaly rows only; no recovered final short-day correction.
const D=752,T=22207,P=20721,H=939,days=222070,months=7520;
const R=[25,23,20,16,11,6,0,-5,-9,-12,-15,-18,-20,-22,24,22,20,17,12,6,0,-5,-9,-13,-17,-20,-23];
const A=[0,18800,36096,51136,63168,71440,75952,75952,72192,65424,56400,45120,31584,16544,0,18048,34592,49632,62416,71440,75952,75952,72192,65424,55648,42864,27824];
const K=[2,3,4,5,5,6,5,4,3,3,3,2,2,2,2,2,3,5,6,6,5,4,4,4,3,3,2];
const V=[260,258,255,251,246,241,235,230,226,223,220,217,215,213,211,213,215,218,223,229,235,240,244,248,252,255,258];
const anomaly=[17663,3043,9144,15245,625,6726],node=[877,279,620,22,363,704],mod=(a,n)=>(a%n+n)%n;
const label=i=>'甲乙丙丁戊己庚辛壬癸'[mod(i,10)]+'子丑寅卯辰巳午未申酉戌亥'[mod(i,12)];
function phase(e,j){
 const raw=j*T,day=Math.floor(raw/D),small=raw%D,ph=mod(raw+anomaly[e],P),i=Math.floor(ph/D),u=ph%D,g=mod(j*160+node[e],H);
 const sign=i<14?-1:1,den=i===27?null:V[i]+sign*Math.floor(K[i]*u/D),denContinuous=i===27?null:V[i]+sign*K[i]*u/D;
 const correction=den===null?null:sign*(A[i]+R[i]*u)/den;
 const correctionContinuous=den===null?null:sign*(A[i]+R[i]*u)/denContinuous;
 const fixed=correction===null?null:Math.floor((small+correction)/D),fixedContinuous=correction===null?null:Math.floor((small+correctionContinuous)/D);
 return {e,j,day,small,anomalyDay:i+1,anomalyRemainder:u,node:g,gate:g<=80||g>=859,den,correction,correctionContinuous,shift:fixed,shiftContinuous:fixedContinuous,meanLabel:label(day+10*e),correctedLabel:fixed===null?null:label(day+10*e+fixed),correctedTimeFromMeanDay:correction===null?null:(small+correction)/D};
}
function index(y){const n=5703+y-443,local=n%608,e=Math.floor(n/608)%6;return {n,local,e,first:Math.floor(local*235/19),count:Math.floor((local+1)*235/19)-Math.floor(local*235/19),leapRemainder:local*235%19};}
function get(y,o){let a=index(y);return {year:y,ordinal:o+1,...a,...phase(a.e,a.first+o)}}

// Mean civil-day versus instant month ownership; corrected labels use fixed mean month names.
const U=342912, qStep=2*(15*304*24+66*24+11)*(U/(304*24)),yearStep=(360*304+1595)*(U/304);
function naming(y,civil){
 const a=index(y),rain=a.local*yearStep,cut=t=>civil?Math.floor(t/U):t,out=[];
 for(let o=0;o<a.count;o++){
  const r=get(y,o),s=r.j*T*(U/D),e=s+T*(U/D);
  const q=Array.from({length:12},(_,k)=>k).filter(k=>cut(rain+k*qStep)>=cut(s)&&cut(rain+k*qStep)<cut(e));
  const month=q.length===1?q[0]+1:out.at(-1)?.month??null;
  out.push({ordinal:o+1,month,leap:q.length===0,qi:q.map(k=>k+1),mean:r.meanLabel,corrected:r.correctedLabel,node:r.node,gate:r.gate,shift:r.shift,small:r.small,anomalyDay:r.anomalyDay});
 }
 return {y,leapRemainder:a.leapRemainder,formula:a.count===13?Math.floor((19-a.leapRemainder)*12/7):null,rows:out};
}
const years=Array.from({length:19},(_,i)=>443+i).map(y=>({y,civil:naming(y,true),instant:naming(y,false)}));
const targets=[{y:453,m:7,raw:'辛丑',type:'eclipse'},{y:454,m:7,raw:'丙戌',note:'丙申',parallel:'丙申',type:'eclipse'},{y:461,m:9,raw:'甲寅',parallel:'甲寅',type:'eclipse'},{y:452,m:11,raw:'己卯',note:'丙子',type:'solar colour; note suspects extra 朔'},{y:454,m:1,raw:'己亥',type:'civil inaugural day; Song shu 6 L162'}];
const obs=targets.map(t=>{let c=naming(t.y,true).rows.find(r=>r.month===t.m&&!r.leap),i=naming(t.y,false).rows.find(r=>r.month===t.m&&!r.leap);return {...t,civil:c,instant:i,meanRaw:c.mean===t.raw,correctedRaw:c.corrected===t.raw,meanNote:t.note?c.mean===t.note:null,correctedNote:t.note?c.corrected===t.note:null}});
const leap=years.filter(x=>x.civil.formula!==null).map(x=>({y:x.y,formula:x.civil.formula,civil:x.civil.rows.find(r=>r.leap)?.month,instant:x.instant.rows.find(r=>r.leap)?.month}));
const boundary=years.filter(x=>x.civil.rows.some((r,i)=>r.leap!==x.instant.rows[i].leap)).map(x=>{let a=index(x.y),r=x.civil.rows.find(r=>r.leap),n=x.civil.rows[r.ordinal];let j=a.first+r.ordinal,moon=j*T*(U/D),qi=a.local*yearStep+(n.month-1)*qStep;return {y:x.y,leapCivil:r.month,leapInstant:x.instant.rows.find(r=>r.leap).month,moonDay:Math.floor(moon/U),qiDay:Math.floor(qi/U),qiMinusMoonMinutes:(qi-moon)*1440/U}});
const checks={yearClosure:yearStep===12*qStep,monthClosure:19*yearStep===235*T*(U/D),civilAllMonths:years.every(x=>x.civil.rows.filter(r=>!r.leap).map(r=>r.month).join(',')==='1,2,3,4,5,6,7,8,9,10,11,12'),instantAllMonths:years.every(x=>x.instant.rows.filter(r=>!r.leap).map(r=>r.month).join(',')==='1,2,3,4,5,6,7,8,9,10,11,12'),civilFormula:leap.every(r=>r.formula===r.civil),instantFormula:leap.every(r=>r.formula===r.instant),rawMeanAll:obs.every(r=>r.meanRaw),rawCorrectedAll:obs.every(r=>r.correctedRaw),noteMeanAll:obs.every(r=>!r.note||r.meanNote),noteCorrectedAll:obs.every(r=>!r.note||r.correctedNote),civil448Leap2:leap.find(r=>r.y===448).civil===2,civil461Leap9:leap.find(r=>r.y===461).civil===9,allEclipseGates:obs.filter(r=>r.type==='eclipse').every(r=>r.civil.gate),civil453Discriminates:obs[0].meanRaw&&obs[0].instant.mean!==obs[0].raw&&!obs[0].instant.gate,raw454InauguralDiscriminates:obs[4].meanRaw&&!obs[4].correctedRaw};
return {scope:'IR059 frozen producer, 19 years 443–461; civil-day versus instantaneous assignment; correction changes label only, not month mapping; notes separate; no short day',leap,boundary,obs,checks};

})();
console.log(JSON.stringify(result,null,2));
