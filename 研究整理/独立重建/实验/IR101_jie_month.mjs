// IR101: source transcription comparison, not ephemeris reconstruction.
// S3824: boundary day inferred from labels by Huang, NOT independent.
// San0674: independent Jingzhe day recorded in source (Huang); daily labels Luo reprint.
const B='子丑寅卯辰巳午未申酉戌亥',G='建除滿平定執破危成收開閉',S='甲乙丙丁戊己庚辛壬癸';
const mod=(x,n)=>(x%n+n)%n;
const fixtures=[
{id:'S.3824v',year:'819 (scholarly dating)',civilPillar:'辛未',old:'午',new:'未',firstDay:3,dayStem:'己',dayBranch:'酉',boundary:6,boundaryEvidence:'inferred from repeated labels, not independent',observed:'平執執執破',editorial:{4:'定'}},
{id:'散0674',year:'939 (scholarly dating)',civilPillar:'丁卯',old:'寅',new:'卯',firstDay:3,dayStem:'乙',dayBranch:'亥',boundary:10,boundaryEvidence:'explicit Jingzhe annotation reported by Huang independently of labels',observed:'收開閉建除滿平平定執破危成收開閉建除滿平',editorial:{}}];
const cases=fixtures.map(f=>{
 const rows=Array.from(f.observed,(obs,i)=>{const day=f.firstDay+i,d=mod(B.indexOf(f.dayBranch)+i,12),stem=S[mod(S.indexOf(f.dayStem)+i,10)],g=G.indexOf(obs);
 const pred=(m)=>G[mod(d-B.indexOf(m),12)];
 return {day,sex:stem+B[d],observed:obs,editorial:f.editorial[day]||null,decodedMonth:B[mod(d-g,12)],solar:pred(day<f.boundary?f.old:f.new),civil:pred(f.new),fixedOld:pred(f.old),early:pred(day<f.boundary-1?f.old:f.new),late:pred(day<f.boundary+1?f.old:f.new)}});
 const keys=['solar','civil','fixedOld','early','late'];
 const score=(corrected=false)=>Object.fromEntries(keys.map(k=>[k,rows.filter(r=>r[k]===(corrected?(r.editorial||r.observed):r.observed)).length]));
 const allBoundaries=Array.from({length:rows.length+1},(_,i)=>{const boundary=f.firstDay+i;return {boundary,score:rows.filter(r=>r.observed===(r.day<boundary?r.fixedOld:r.civil)).length}});
 return {...f,rows,strict:score(),editorialScore:score(true),disagreementDays:rows.filter(r=>r.solar!==r.civil).length,allBoundaries};
});
const other={id:'P.4983',year:'892 (scholarly dating)',civilPillar:'癸丑',newMoon:'辛未',jie:'庚辰',jieDay:mod(S.indexOf('庚')-S.indexOf('辛'),10)+1,priorPillar:'壬子',labelMismatchDays:9,scope:'no daily jianchu targets, not scored'};
if(cases[0].strict.solar!==4||cases[0].strict.civil!==2||cases[1].strict.solar!==20||cases[1].strict.civil!==13||other.jieDay!==10)throw Error('unexpected');
console.log(JSON.stringify({scope:'text-based, day-level, no native qi time or natal month pillar identified',cases,other},null,2));
