function run(){
 const mod=(x,n)=>(x%n+n)%n, checks=[],ok=(n,b)=>{if(!b)throw Error(n);checks.push(n)};
 const stems="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥",name=i=>stems[mod(i,10)]+branches[mod(i,12)];
 const rows=Array.from({length:71},(_,y)=>{const winter=mod(18+6*y,60),control=mod(36*y,60),offset=mod(control-winter,60);return {y,winter,winterName:name(winter),control,controlName:name(control),offset,abs:366*y+offset,continuous72Phase:mod(6*y,72),continuous360Phase:mod(6*y,360)}});
 for(let y=0;y<70;y++){let gap=rows[y+1].abs-rows[y].abs;rows[y].nextGap=gap;rows[y].residualAgainst360=gap-360}
 const hist=Object.fromEntries([...new Set(rows.slice(0,-1).map(r=>r.nextGap))].map(k=>[k,rows.slice(0,-1).filter(r=>r.nextGap===k).length]));
 const first=(max,p)=>Array.from({length:max},(_,i)=>i+1).find(p);
 const periods={annual6:first(360,n=>mod(6*n,60)===0),control36:first(360,n=>mod(36*n,60)===0),relative30:first(360,n=>mod(30*n,60)===0),joint:first(360,n=>mod(6*n,60)===0&&mod(36*n,60)===0),joint72:first(360,n=>mod(6*n,60)===0&&mod(36*n,60)===0&&mod(6*n,72)===0),joint360:first(360,n=>mod(6*n,60)===0&&mod(36*n,60)===0&&mod(6*n,360)===0)};
 ok("five label order",rows.slice(0,6).map(r=>r.controlName).join()==="甲子,庚子,丙子,壬子,戊子,甲子");
 ok("alternating offset",rows.every(r=>r.offset===(r.y%2?12:42)));
 ok("physical gaps",hist[336]===35&&hist[396]===35);
 ok("periods",Object.values(periods).join()==="10,5,2,10,60,60");
 ok("70 not continuous",rows[70].continuous360Phase===60&&rows[70].continuous72Phase===60);
 const q=1461,years=[19,70,76,80,304,1520].map(n=>({n,dayNumerator:n*q,dayDenominator:4,days:n*q/4,mod60Numerator:mod(n*q,240),mod60:mod(n*q,240)/4,monthNumerator:235*n,monthDenominator:19,wholeLunarMonths:n%19===0}));
 const quadrature={dayReturn:first(1520,n=>mod(q*n,240)===0),wholeMonthTimeReturn:first(1520,n=>n%19===0&&q*n%4===0),joint:first(1520,n=>n%19===0&&mod(q*n,240)===0),jointTarget36:first(1520,n=>n%19===0&&mod(q*n,240)===144),deities:Array.from({length:6},(_,i)=>({n:304*i,mod60:mod(q*304*i,240)/4,name:name(mod(q*304*i,240)/4)})),blocks:Array.from({length:21},(_,i)=>({i,n:76*i,days:27759*i,mod60:mod(27759*i,60),name:name(mod(27759*i,60))}))};
 ok("four-quarter periods",quadrature.dayReturn===80&&quadrature.wholeMonthTimeReturn===76&&quadrature.joint===1520&&quadrature.jointTarget36===304);
 ok("304 days",years.find(r=>r.n===304).days===111036);
 ok("76 days",years.find(r=>r.n===76).days===27759);
 ok("1520 days",years.find(r=>r.n===1520).days===555180);
 ok("same five labels",quadrature.deities.map(r=>r.name).join()===rows.slice(0,6).map(r=>r.controlName).join());
 const mask=Array.from({length:360},(_,d)=>[45,135,225,315].some(e=>d>=e-18&&d<e)), overlap=(a,b)=>mask.slice(a,b).filter(Boolean).length;
 const earthwork={scope:"Ideal solar-longitude degrees, not elapsed days: winter solstice 0/360, four starts 45,135,225,315; fixed 18-degree proxies, Xiaoxue330 to solstice360. No actual stellar visibility calculation.",soilWindows:[[27,45],[117,135],[207,225],[297,315]],activeEarthwork:[330,360],nominalWidth:30,overlap:overlap(330,360),separation:330-315};
 ok("earthwork no overlap",earthwork.overlap===0&&mask.filter(Boolean).length===72);
 return {scope:"Independent diagnostic: separate annual date index, annual control index, continuous 72/360 phases; first occurrence of named sexagenary day on/after winter solstice is a hypothesis, not historical rule. Four-quarter exact rational model only; earthwork longitude proxy not historical day lengths.",checks,rows,hist,periods,years,quadrature,earthwork};
}
console.log(JSON.stringify(run(),null,2));
