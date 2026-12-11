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
const rows=[];for(let y=445;y<=446;y++){let a=index(y);for(let o=0;o<a.count;o++)rows.push(get(y,o))}
const next=get(447,0);
const lengths=rows.map((r,i)=>{const n=rows[i+1]??next;return {year:r.year,ordinal:r.ordinal,meanLength:n.day-r.day,correctedLength:r.shift===null||n.shift===null?null:n.day+n.shift-r.day-r.shift}});
function runs(key,len){const o=[];for(let i=0;i+len<=lengths.length;i++){const q=lengths.slice(i,i+len);if(q.every(x=>x[key]===q[0][key])&&q[0][key]!==null)o.push({year:q[0].year,ordinal:q[0].ordinal,length:q[0][key],count:len})}return o}
const boundaries=anomaly.map((_,e)=>phase(e,0));
const anchors=[{year:445,month:1,observed:'辛卯',...get(445,0)},{year:446,month:6,observed:'癸未',...get(446,5)},{year:451,month:1,observed:'丙戌',...get(451,0)}];
const checks={yearLengthClosure:months*T===days*D,anomalyOffsets:anomaly.every((a,i)=>i===5||mod(a+months*T,P)===anomaly[i+1]),nodeOffsets:node.every((a,i)=>i===5||mod(a+months*160,H)===node[i+1]),ordinaryTableRecurrence:A.every((a,i)=>i===26||i===13||a+R[i]*D===A[i+1]),meanDates:anchors.every(a=>a.meanLabel===a.observed),correctedDates:anchors.every(a=>a.correctedLabel===a.observed),eclipseGate446:anchors[1].gate,epochRetreatExists:boundaries.some(a=>a.shift===-1),allKnownShiftRobust:rows.every(a=>a.shift===a.shiftContinuous),officialMonths29or30:lengths.every(a=>[29,30].includes(a.meanLength)),correctedMonths29or30:lengths.every(a=>a.correctedLength===null||[29,30].includes(a.correctedLength)),eraNames:boundaries.map(a=>a.meanLabel).join('')==='甲子甲戌甲申甲午甲辰甲寅',raw929Recurrence:node.every((a,i)=>i===5||mod(a+months*160,929)===node[i+1])};
console.log(JSON.stringify({scope:'transmitted Yuanjia ordinary-day correction applied to all lunations as proposal counterfactual, official mean dates separate; first-year 445 ordinal not full leap naming; no short day implementation',anchors,rows,lengths,next,boundaries,threeBig:{mean:runs('meanLength',3).filter(a=>a.length===30),corrected:runs('correctedLength',3).filter(a=>a.length===30)},twoSmall:{mean:runs('meanLength',2).filter(a=>a.length===29),corrected:runs('correctedLength',2).filter(a=>a.length===29)},checks},null,2));
