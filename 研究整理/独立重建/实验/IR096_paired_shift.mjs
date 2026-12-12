// IR096 conditional re-use; Node entry, actual V8 run.
import fs from 'node:fs';
const load=p=>JSON.parse(fs.readFileSync(new URL('../原始结果/'+p,import.meta.url),'utf8'));
const result=((prior,ordinary,special)=>{
const B="子丑寅卯辰巳午未申酉戌亥",S="甲乙丙丁戊己庚辛壬癸",P=[2,4,5,7,5,7,8,10,11,1],mod=x=>(x%12+12)%12;
const c=prior.rows.find(r=>r.id===105);
const pairs=[{case:105,day:c.day,recorded:[c.g,c.h],alternative:["寅","辰"],target:c.tr,status:"alternative hypothetical, not attested"},{case:69,day:"丙子",recorded:["卯","戌"],alternative:["寅","酉"],target:"巳戌卯",status:"explicit editorial correction in electronic text"}];
function calc(day,g,h){let d=mod(B.indexOf(g)-B.indexOf(h)),p=P[S.indexOf(day[0])],b=B.indexOf(day[1]),T=x=>mod(x+d),plate=Array.from({length:12},(_,i)=>B[T(i)]).join(""),lessons=[B[T(p)]+day[0],B[T(T(p))]+B[T(p)],B[T(b)]+day[1],B[T(T(b))]+B[T(b)]],tr=ordinary.compactRows.find(r=>r[0]===day&&r[1]===d)?.[3]??special.rows.find(r=>r.book.day===day&&r.book.d===d)?.book.tr??null;return {g,h,d,plate,lessons,tr};}
const rows=pairs.map(p=>{let a=calc(p.day,...p.recorded),b=calc(p.day,...p.alternative);let orbit=Array.from({length:12},(_,k)=>calc(p.day,B[mod(B.indexOf(p.recorded[0])+k)],B[mod(B.indexOf(p.recorded[1])+k)]));return {...p,a,b,orbit,allSame:orbit.every(x=>x.plate===a.plate&&x.lessons.join()===a.lessons.join()&&x.tr===a.tr),targetMatch:a.tr===p.target&&b.tr===p.target};});
if(rows.some(r=>!r.allSame||!r.targetMatch))throw Error("invariant");
return {scope:"conditional saved chart outputs, no recalculation of old ephemeris; textual case69 explicit editorial correction, case105 hypothetical only",inputBlobs:{prior:"86e48e49506f27f27633b761194d2dcfaa193b63",ordinary:"43edab3b995ea2bcc4a1e63542aa9b628a90ef81",special:"75212352777e0d2a7c604c09dcf8bf5cf481a3c8"},rows};
})(load('IR095_boundary_cases.json'),load('IR089_harm_endpoints.json'),load('IR092_missing_lessons.json'));
console.log(JSON.stringify(result,null,2));
