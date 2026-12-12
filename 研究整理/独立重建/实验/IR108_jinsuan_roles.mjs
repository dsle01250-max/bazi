// IR108. Inputs transcribed from Jin 2023 tables 1,4,5; not manuscript.
const S='甲乙丙丁戊己庚辛壬癸',B='子丑寅卯辰巳午未申酉戌亥';
const mod=(n,m)=>(n%m+m)%m;
const cyc=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]);
const step=(p,n)=>cyc[mod(cyc.indexOf(p)+n,60)];
const obs=['壬寅','癸卯','甲辰','乙巳','丙午','丁未','戊申','乙酉','庚戌','辛亥','壬子','癸丑','甲寅','乙卯','丙辰','丁巳/戊午','己未','庚申','辛酉','壬戌','癸亥','甲子','乙丑','丙寅','丁卯','戊辰','己巳','庚午','辛未','壬申','癸酉','甲戌','乙亥','丙子','丁丑','戊寅','己卯','庚辰','辛巳'];
const rows=obs.map((v,i)=>{const a=i+37,raw=v.split('/'),nominal=step('丙寅',a-1),birthYear=step('庚寅',a-1),local=step('丙寅',a-1+(a>=53?1:0));return {age:a,raw,nominal,birthYear,local,nominalMatch:raw.includes(nominal),yearMatch:raw.includes(birthYear),branchMatch:raw.some(x=>x[1]===nominal[1]),localMatch:raw.includes(local)}});
const count=f=>rows.filter(f).length;
const global=Array.from({length:60},(_,k)=>({k,n:count(r=>r.raw.includes(step(r.nominal,k)))}));
const flat=rows.flatMap(r=>r.raw),flatPred=flat.map((_,i)=>step('丙寅',36+i));
const periodLabels=['己丑','庚寅','辛卯','壬辰','癸巳','甲午'];
const periods=periodLabels.map((p,i)=>({observed:p,expected:step('丙戌',3+i),nominalStart:22+i*10,rawStart:[32,32,42,52,62,72][i],rawEnd:[42,41,52,61,72,82][i]}));
const triad=(b,day)=>{const x=[['寅午戌','日木土','木日土'],['申子辰','土水木','水土木'],['亥卯未','金火月','火金月'],['巳酉丑','金月火','月金火']].find(r=>r[0].includes(b));return Array.from(x[day?1:2]);};
const T={'日':28,'月':24,'金':26,'木':30,'水':24,'火':28,'土':26};
const candidates=[['luminary_day','卯',true],['asc_day','寅',true],['luminary_night','申',false],['asc_night','寅',false]].flatMap(([name,b,day])=>['equal','planet'].map(rule=>{const roles=triad(b,day),durations=roles.map(p=>rule==='equal'?25:T[p]);return {name,rule,roles,durations,roleMatch:roles.filter((x,i)=>x==='金火月'[i]).length,durationMatch:durations.filter(x=>x===25).length};}));
const out={scope:'editorial tables; age-index labels only; no physical age boundaries recovered',small:{rows,nominal:count(r=>r.nominalMatch),birthYear:count(r=>r.yearMatch),branch:count(r=>r.branchMatch),local:count(r=>r.localMatch),globalBest:global.filter(x=>x.n===Math.max(...global.map(y=>y.n))),flatCount:flat.length,flatMatches:flat.filter((v,i)=>v===flatPred[i]).length,flatErrors:flat.flatMap((v,i)=>v===flatPred[i]?[]:[{index:i,observed:v,expected:flatPred[i]}])},large:periods,triplicity:candidates};
if(rows.length!==39||out.small.nominal!==15||out.small.local!==38||out.small.flatMatches!==39||out.small.birthYear!==0||periods.some(x=>x.expected!==x.observed))throw Error('regression');
console.log(JSON.stringify(out,null,2));
