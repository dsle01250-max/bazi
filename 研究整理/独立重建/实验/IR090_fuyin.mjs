// IR090: use saved IR089, no rerun of prior algorithms.
import fs from 'node:fs';
const data=JSON.parse(fs.readFileSync(new URL('../原始结果/IR089_harm_endpoints.json',import.meta.url),'utf8'));
const result=(()=>{
const B="子丑寅卯辰巳午未申酉戌亥",S="甲乙丙丁戊己庚辛壬癸",P=[2,4,5,7,5,7,8,10,11,1],E=[4,2,0,0,2,1,1,2,3,3,2,4],SE=[0,0,1,1,2,2,3,3,4,4],C=[3,10,5,0,4,8,6,1,2,9,7,11];
const ke=(a,b)=>(b-a+5)%5===2,opp=x=>(x+6)%12,day=n=>S[n%10]+B[n%12],str=a=>a.map(x=>B[x]).join("");
if(new Set(C).size!==12||C.some((v,i)=>C[C[C[C[C[C[i]]]]]]!==i))throw Error("permutation");
function fuyin(n,mode){let s=n%10,b=n%12,p=P[s],hasKe=ke(SE[s],E[p])||ke(E[p],SE[s]),a=hasKe?p:s%2===0?p:b,m=C[a],z,kind=hasKe?(s===9?'不虞':'杜传'):s%2?'自信':'自任',why=hasKe?'克':'阴阳';
 if(mode==='identity')return {tr:str([a,a,a]),kind,why};
 if(mode==='pure')return {tr:str([a,C[a],C[C[a]]]),kind,why};
 if(m===a){m=hasKe?b:s%2?p:b;kind='杜传';why+='>初自刑换日辰';}
 if((mode==='jingouInitialOpp'||mode==='jingouDayOpp')&&s===1){m=opp(mode==='jingouInitialOpp'?a:b);why+='>六乙辰冲候选';}
 z=C[m];if(z===m){z=opp(m);why+='>中自刑取冲';}
 if(mode==='book'||mode==='noRepeat'){if((mode==='book'&&[3,5,7].includes(s)&&b===3)||(mode==='noRepeat'&&z===a)){z=opp(m);kind='杜传';why+='>阻断二环';}}
 return {tr:str([a,m,z]),kind,why};
}
const modes=['identity','pure','base','book','noRepeat','jingouInitialOpp','jingouDayOpp'];
const rows=Array.from({length:60},(_,n)=>({day:day(n),stemPalace:B[P[n%10]],branch:B[n%12],...Object.fromEntries(modes.map(k=>[k,fuyin(n,k)]))}));
// Direct image readings, indexed by printed page. No inferred target for cropped cells.
const table=[
[30,'甲子','寅巳申','自任'],[30,'乙丑','辰丑戌','杜传'],[30,'丙寅','巳申寅','自任'],[30,'丁卯','卯子午','杜传'],
[31,'戊辰','巳申寅','自任'],[31,'己巳','巳申寅','自信'],[31,'庚午','申寅巳','自任'],[31,'辛未','未丑戌','自信'],
[32,'壬申','亥申寅','杜传'],[32,'癸酉','丑戌未','不虞'],[32,'甲戌','寅巳申','自任'],
[33,'丙子','巳申寅','自任'],[33,'丁丑','丑戌未','自信'],[33,'戊寅','巳申寅','自任'],[33,'己卯','卯子午','杜传'],
[36,'丁亥','亥未丑','杜传'],[36,'戊子','巳申寅','自任'],[36,'己丑','丑戌未','自信'],[36,'庚寅','申寅巳','自任'],
[37,'辛卯','卯子午','杜传'],[37,'壬辰','亥辰戌','杜传'],[37,'癸巳','丑戌未','不虞'],[37,'甲午','寅巳申','自任'],
[41,'丙午','巳申寅','自任'],[41,'丁未','未丑戌','自信'],[41,'戊申','巳申寅','自任'],
[42,'己酉','酉未丑','杜传'],[42,'庚戌','申寅巳','自任'],[42,'辛亥','亥戌未','杜传']].map(([page,day,tr,kind])=>({page,day,tr,kind,constructing:['丁卯','己卯','辛卯','丁丑','壬辰'].includes(day),candidate:rows.find(r=>r.day===day)}));
const score=Object.fromEntries(modes.map(k=>[k,{n:table.length,tr:table.filter(r=>r.candidate[k].tr===r.tr).length,category:table.filter(r=>r.candidate[k].kind===r.kind).length,nonConstructing:table.filter(r=>!r.constructing&&r.candidate[k].tr===r.tr).length,errors:table.filter(r=>r.candidate[k].tr!==r.tr).map(r=>[r.day,r.tr,r.candidate[k].tr])}]));
const categories=Object.fromEntries(['base','book','noRepeat'].map(k=>[k,Object.fromEntries(['不虞','自任','自信','杜传'].map(c=>[c,rows.filter(r=>r[k].kind===c).length]))]));
const priorTies=data.tieCases.filter(x=>x.category==='仲').map(r=>({...r,printedLabel:r.day==='丁卯'?'涉害':'察微',printedPage:({丁卯:30,庚午:31,庚戌:42})[r.day]}));
const coverage=data.compactRows.filter(r=>r[3]!==null).length,patchedReverse=data.reverse.filter(r=>r.output.tr===r.expected).length;
const out={scope:'conditional fuyin; printed table sample same book, not historical timed charts',priorBlob:'43edab3b995ea2bcc4a1e63542aa9b628a90ef81',priorTies,previousCoverage:coverage,patchedReverse,unionConditional:coverage+60+patchedReverse,cycles:[[2,5,8],[1,10,7],[0,3],[4],[6],[9],[11]].map(str),categories,printedTotals:{不虞:6,自任:24,自信:9,杜传:21},score,table,bookVsBase:rows.filter(r=>r.book.tr!==r.base.tr).map(r=>[r.day,r.base.tr,r.book.tr]),repeatDiff:rows.filter(r=>r.book.tr!==r.noRepeat.tr).map(r=>[r.day,r.book.tr,r.noRepeat.tr]),yi:rows.filter(r=>r.day[0]==='乙').map(r=>[r.day,r.book.tr,r.jingouInitialOpp.tr,r.jingouDayOpp.tr]),rows};
if(coverage!==559||out.unionConditional!==621||out.bookVsBase.length!==3||out.repeatDiff.length!==0)throw Error(JSON.stringify({coverage,union:out.unionConditional,bookVsBase:out.bookVsBase,repeatDiff:out.repeatDiff}));
return out;
})();
console.log(JSON.stringify(result,null,2));
