const raw="乙未 癸巳\n甲午 丙申\n丁酉 乙未\n丙申 戊戌\n己亥 丁酉\n戊戌 庚子\n辛丑 己亥\n庚子 壬寅\n癸卯 辛丑\n壬寅 甲辰\n乙巳 癸卯\n甲辰 丙午\n丁未 乙巳\n丙午 戊申\n己酉 丁未\n戊申 庚戌\n辛亥 己酉\n庚戌 壬子\n癸丑 辛亥\n壬子 甲寅\n乙卯 癸丑\n甲寅 丙辰\n丁巳 乙卯\n丙辰 戊午\n己未 丁已\n戊午 庚申\n辛酉 己未\n庚申 壬戌\n癸亥 辛酉\n壬戌 甲子\n乙丑 癸亥\n甲子 丙寅\n丁卯 乙丑\n丙寅 戊辰\n己巳 丁卯\n戊辰 庚午\n辛未 己巳\n庚午 壬申\n癸酉 辛未\n壬申 甲戌\n乙亥 癸酉\n甲戌 丙子\n丁丑 乙亥\n丙子 戊寅\n己卯 丁丑\n戊寅 庚辰\n辛巳 己卯\n庚辰 壬午\n癸未 辛巳\n壬午 甲申\n乙酉 癸未\n甲申 丙戌\n丁亥 乙酉\n丙戌 戊子\n己丑 丁亥\n戊子 庚寅\n辛卯 己丑\n庚寅 壬辰\n癸巳 辛卯\n壬辰 甲午";
const jp="未巳 午申 酉未 申戌 亥酉 戌子 丑亥 子寅 卯丑 寅辰 巳卯 辰午";
const calc=(raw,jp)=>{
const mod=(a,n)=>(a%n+n)%n,S=[..."甲乙丙丁戊己庚辛壬癸"],B=[..."子丑寅卯辰巳午未申酉戌亥"],C=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]),P=b=>Math.min(b,12-b),name=n=>C[mod(n,60)];
const rows=raw.split("\n").flatMap((line,n)=>line.split(" ").map((t,f)=>{
 const e=n%2===f?1:-1, y=mod(n+30+e,60), s=mod(n%10+(n%2===0?1:-1),10),b=mod(n%12+6+e,12), z=C.indexOf(S[s]+B[b]), sourceInput=n===15?"巳卯":C[n], normalized=t.replace("已","巳");
 return {n,f,sourceInput,sourceOutput:t,normalizedInput:C[n],normalizedOutput:normalized,A:name(y),B:name(z),validRaw:C.includes(sourceInput)&&C.includes(t),a:normalized===name(y),b:normalized===name(z),branch:B[b],star:P(b),half:C.filter((x,i)=>i%12===b&&i!==y),aInvolution:mod(y+30-e,60)===n,bInvolution:(mod(z%10+(z%2===0?1:-1),10)===n%10&&mod(z%12+6-e,12)===n%12)};
}));
const sourceJP=jp.split(" ");const JP=sourceJP.flatMap((a,n)=>[...a].map((t,f)=>{let r=rows.find(a=>a.n===n&&a.f===f);return {n,f,source:t,pred:r.branch,match:t===r.branch}}));
const stats=rs=>({n:rs.length,A:rs.filter(x=>x.a).length,B:rs.filter(x=>x.b).length});
return {raw:stats(rows.filter(r=>r.validRaw)),normalized:stats(rows),male:stats(rows.filter(r=>r.f===0)),female:stats(rows.filter(r=>r.f===1)),bothModels:rows.filter(x=>x.A===x.B).length,branchAgreement:rows.every(x=>x.A[1]===x.B[1]),involutions:[rows.filter(r=>r.aInvolution).length,rows.filter(r=>r.bInvolution).length],halfCount:rows.reduce((a,r)=>a+r.half.length,0),JPMatch:JP.filter(r=>r.match).length,JP,rows,anchors:{dunhuang:[{n:0,f:0,target:"乙未"},{n:0,f:1,target:"乙巳"}].map(t=>({...t,A:rows.find(r=>r.n===t.n&&r.f===t.f).A,B:rows.find(r=>r.n===t.n&&r.f===t.f).B}))}};
};
console.log(JSON.stringify(calc(raw,jp),null,2));
