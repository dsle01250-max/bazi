// IR085: read-off of S.276 electronic edition, 933 as catalogued.
// No absolute epoch, modern ephemeris, or historical solar-term producer is inferred.
const blocks=[
{m:3,start:9,len:30,branches:"酉戌亥子丑寅卯辰巳戌未辰酉戌亥子丑寅卯辰巳午",labels:"执破危成收开闭建除满平定执破危成收开闭建除满"},
{m:4,start:1,len:29,branches:"未申酉戌亥子丑寅卯辰己午未申酉戌亥子丑寅卯辰巳午未申酉戌亥",labels:"平定执破破危成收开闭建除满平定执破危成收开闭建除满平定执破"},
{m:5,start:1,len:30,branches:"子丑寅卯辰巳午未申酉戌亥子丑寅卯辰巳午未申酉戌亥子丑寅卯辰巳",labels:"危成收开闭建建除满平定执破危成收开闭建除满平定执破危成收开闭"},
{m:6,start:1,len:30,branches:"午未申酉戌亥子丑寅卯辰巳午未申酉戌亥子丑寅卯辰巳午未申酉戌亥",labels:"建除满平定执执破危成收开闭建除满平定执破危成?开闭建除满平定"},
{m:7,start:1,len:14,branches:"子丑寅卯辰巳午未申酉戌亥子丑",labels:"执破危成收开闭闭建除满平定执"}];
const names="建除满平定执破危成收开闭",br="子丑寅卯辰巳午未申酉戌亥",stems="甲乙丙丁戊己庚辛壬癸",mod=(x,m=12)=>(x%m+m)%m;
const cut={4:5,5:7,6:7,7:8}; // Explicit n-month jie labels, not inferred from observed officers.
const rows=[];let i=0;
for(const b of blocks){
 if(b.branches.length!==b.labels.length||b.labels.length!==b.len-b.start+1)throw Error('transcription length');
 for(let k=0;k<b.labels.length;k++,i++){
 let d=b.start+k,m=b.m,db=mod(9+i),raw=b.branches[k],obs=b.labels[k]==="?"?"开收":b.labels[k];
 let mb=mod(m+1-(cut[m]&&d<cut[m]?1:0));
 let early=(m===3&&d>=28||m===4)?5:mb;
 let f=x=>names[mod(db-x)];
 rows.push({m,d,expectedGanzhi:stems[mod(1+i,10)]+br[db],rawBranch:raw,observed:obs,monthBranch:br[mb],solar:f(mb),lunar:f(mod(m+1)),free:names[mod(5+i)],earlySummer:f(early),rawSolar:br.includes(raw)?names[mod(br.indexOf(raw)-mb)]:null});
 }
}
const keys=["solar","lunar","free","earlySummer","rawSolar"];
const score=Object.fromEntries(keys.map(k=>[k,rows.filter(r=>r[k]===r.observed).length]));
const unambiguous=rows.filter(r=>r.observed.length===1);
const literalValid=unambiguous.filter(r=>br.includes(r.rawBranch));
const literalConsecutive=unambiguous.filter(r=>r.expectedGanzhi[1]===r.rawBranch);
const boundaries=Object.entries(cut).map(([m,d])=>{m=+m;let a=rows.filter(r=>r.m===m&&Math.abs(r.d-d)<=1);return {m,d,rows:a,observedRepeat:a[0].observed===a[1].observed,solarRepeat:a[0].solar===a[1].solar}});
const p3507=[{month:1,day:1,ganzhi:"庚寅",jieDay:6,observed:"除"},{month:2,day:1,ganzhi:"己未",jieDay:7,observed:"执"},{month:3,day:1,ganzhi:"己丑",jieDay:8,observed:"开"}].map(r=>({...r,solar:names[mod(br.indexOf(r.ganzhi[1])-r.month)],lunar:names[mod(br.indexOf(r.ganzhi[1])-r.month-1)]}));
const draft={proposedYear:978,otherPossibleYear:918,month:2,day:19,branch:"酉",observed:"破",solarIfMao:names[mod(9-3)],freeIfAnchored:"破",sourceReportsNoJieRepeat:true,fullDailyTranscriptionUnavailable:true};
const summary={n:rows.length,score,unambiguous:unambiguous.length,unambiguousScore:Object.fromEntries(keys.map(k=>[k,unambiguous.filter(r=>r[k]===r.observed).length])),literalValid:literalValid.length,literalValidScore:literalValid.filter(r=>r.rawSolar===r.observed).length,literalConsecutive:literalConsecutive.length,literalConsecutiveScore:literalConsecutive.filter(r=>r.solar===r.observed).length,branchMismatches:rows.filter(r=>r.rawBranch!==r.expectedGanzhi[1]).length,boundaryRepeats:boundaries.filter(r=>r.observedRepeat).length,p3507Solar:p3507.filter(r=>r.solar===r.observed).length,p3507Lunar:p3507.filter(r=>r.lunar===r.observed).length};
if(rows.length!==125||score.solar!==124||boundaries.length!==4||summary.boundaryRepeats!==4||summary.literalConsecutive!==121||summary.literalConsecutiveScore!==121)throw Error('validation');
console.log(JSON.stringify({scope:"conditional historical day-note test, source dates and explicit jie labels fixed, not historical solar term or absolute epoch production",summary,boundaries,anomalies:rows.filter(r=>r.solar!==r.observed||r.rawBranch!==r.expectedGanzhi[1]),p3507,draft,rows},null,2));
