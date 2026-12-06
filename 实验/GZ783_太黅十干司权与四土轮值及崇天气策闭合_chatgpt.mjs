// GZ783 frozen GZ622/GZ782 minimal input
function run(input){
 const checks=[],ck=(k,v)=>{if(!v)throw Error(k);checks.push(k)},mod=(x,n)=>(x%n+n)%n;
 const phase=[..."木火金水"],soil=[..."辰未戌丑"],stems=[["甲","乙","戊"],["丙","丁","己"],["庚","辛","戊"],["壬","癸","己"]];
 const days=Array.from({length:360},(_,d)=>{const q=Math.floor(d/90),within=d%90,part=within<36?0:within<72?1:2;return {d,q,within,part,stem:stems[q][part],phase:part===2?"土":phase[q],seasonSoil:soil[q],center36:soil[Math.floor(mod(d-36,360)/90)],center35:soil[Math.floor(mod(d-35,360)/90)],yangModel:d<18||d>=342||(d>=162&&d<198)}});
 const stemCounts=Object.fromEntries([..."甲乙丙丁戊己庚辛壬癸"].map(x=>[x,days.filter(d=>d.stem===x).length]));
 ck("all ten stems each 36 in Taiqian main authority partition",Object.values(stemCounts).every(x=>x===36));
 const centerShift=[35,36].map(s=>({shift:s,match:days.filter(x=>x.seasonSoil===x["center"+s]).length,byPart:[0,1,2].map(part=>({part,total:days.filter(x=>x.part===part).length,match:days.filter(x=>x.part===part&&x.seasonSoil===x["center"+s]).length}))}));
 ck("six-day offset clock retains all 72 soil windows, 216 overall",centerShift[1].match===216&&centerShift[1].byPart[2].match===72&&centerShift[1].byPart[0].match===0&&centerShift[1].byPart[1].match===144);
 ck("one-day alternate anchor retains all soil and adds four matches",centerShift[0].match===220&&centerShift[0].byPart[2].match===72);
 const comparison={totalOld:days.filter(x=>x.part===2).length,totalYang:days.filter(x=>x.yangModel).length,overlap:days.filter(x=>x.part===2&&x.yangModel).length,oldOnly:days.filter(x=>x.part===2&&!x.yangModel).length,yangOnly:days.filter(x=>x.part!==2&&x.yangModel).length};
 ck("Yang Shiqiao dual 36-day windows same total, overlap only 36",comparison.totalOld===72&&comparison.totalYang===72&&comparison.overlap===36&&comparison.oldOnly===36&&comparison.yangOnly===36);
 const roles=[..."印食財官"],roleRows=phase.map((e,q)=>({center:soil[q],host:e,印:phase[q],食:phase[mod(q+1,4)],財:phase[mod(q+2,4)],官:phase[mod(q+3,4)]}));
 const raw=[["丑","水","木","火","金"],["辰","木","火","金","水"],["未","火","金","水","木"],["戌","金","水","木","火"]];
 ck("rotating local roles reproduce all 16 explicit table fields",raw.every(([z,...v])=>roles.every((k,i)=>roleRows.find(x=>x.center===z)[k]===v[i])));
 const fixed={印:"火",食:"金",財:"水",官:"木"};
 ck("static soil standard roles equal only one row",roleRows.filter(x=>roles.every(k=>x[k]===fixed[k])).length===1);
 ck("each field ranges across all four phases",roles.every(k=>new Set(roleRows.map(x=>x[k])).size===4));
 // 崇天 integer units = 1/(10590*36) day. Annual published Y and printed qi
 const D=10590n,M=36n,Y=3867940n*M,Q=(15n*D+5314n)*M+6n,H=(3n*D+462n)*M+30n,B=(6n*D+925n)*M+24n,C=(5n*D+771n)*M+14n;
 const expected=5n*H,den=D*M,err=24n*Q-Y;
 ck("Chongtian annual and candidate qi closure exact",24n*expected===Y&&2n*H===B&&3n*C===expected);
 ck("published qi exceeds candidate by 3000 small-remainder units",Q-expected===3000n*M&&err===72000n*M);
 const cal={D:String(D),secondsBase:String(M),unitDenominator:String(den),yearTicks:String(Y),printedQiTicks:String(Q),candidateQiTicks:String(expected),candidateRemainder:[2314,6],candidateQiDays:Number(expected)/Number(den),printedQiDays:Number(Q)/Number(den),yearErrorTicks:String(err),yearErrorDays:Number(err)/Number(den),sourceControl:{fromYear:String(Y/24n),fromSoil:String(5n*H),fromHex:String(5n*B/2n),fromHou:String(3n*C)},frozenGZ622:input.frozen};
 ck("four separate arithmetic reconstructions agree",Object.values(cal.sourceControl).every(x=>x===String(expected)));
 return {scope:"Nominal 360-day Lichun coordinate. Taiqian six-after boundary uses plus six from 0-based solar-term day, plus five sensitivity included. Yang Shiqiao two 36-day windows explicit alternative not observed historical calendar. Local role rotation compares abstract labels, not actual prediction. Chongtian printed figure vs internal numerical closure; candidate emendation not a verified manuscript reading.",checks,days,stemCounts,centerShift,comparison,roleRows,cal,oldStemOverlap:input.oldStemOverlap};
}
const input={"frozen":[{"name":"统元","S":3.043696489,"deltaHalfOrDoubleSeconds":0},{"name":"乾道","S":3.07703,"deltaHalfOrDoubleSeconds":2880},{"name":"淳熙","S":3.043696809,"deltaHalfOrDoubleSeconds":0},{"name":"会元","S":3.043697674,"deltaHalfOrDoubleSeconds":0}],"oldStemOverlap":[16,16,16,12,8,12,16,16,16,16]};
console.log(JSON.stringify(run(input),null,2));
