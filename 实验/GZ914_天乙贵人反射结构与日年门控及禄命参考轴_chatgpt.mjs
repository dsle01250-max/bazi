// GZ914 actual V8, frozen GZ21 paths; Node CLI not run.
function run(yang,yin){
 const B=[..."子丑寅卯辰巳午未申酉戌亥"],S=[..."甲乙丙丁戊己庚辛壬癸"],mod=x=>(x%12+12)%12,idx=b=>B.indexOf(b),day=[..."丑子亥亥丑子丑午巳巳"],night=[..."未申酉酉未申未寅卯卯"];
 const rows=S.map((s,i)=>({s,day:day[i],night:night[i],yang:yang[(i+5)%10],yin:yin[(i+5)%10]})).map(x=>({...x,sameOrder:x.day===x.yang&&x.night===x.yin,samePair:[x.day,x.night].sort().join()===[x.yang,x.yin].sort().join(),reflect:mod(idx(x.day)+idx(x.night)),offset:mod(idx(x.night)-idx(x.day))}));
 const maps=[];for(let a of [1,5,7,11])for(let c=0;c<12;c++){if(rows.every(x=>mod(a*idx(x.day)+c)===idx(x.night)))maps.push([a,c]);}
 const inverse=rows.filter(x=>!x.sameOrder).map(x=>x.s),same=rows.filter(x=>x.sameOrder).map(x=>x.s);
 const seasonal=rows.filter(x=>["甲","戊","庚"].includes(x.s)).map(x=>({s:x.s,upper:"未",lower:"丑",upperIsYang:x.yang==="未",upperIsNight:x.night==="未"}));
 const time=Array.from({length:24},(_,h)=>({h,ziwu:h<12,sun:h>=6&&h<18,yinshen:h>=4&&h<16}));
 const mismatch=(a,b)=>time.filter(x=>x[a]!==x[b]).length;
 const cases=[{id:"天元变化书",pillars:["丁卯","丙午","乙巳","丁亥","丁酉"],targets:["亥","酉"],positions:[3,4]},{id:"福星扶贵人",pillars:["壬子","癸卯","庚戌","庚辰"],targets:["卯","巳"],positions:null}].map(c=>{let yr=rows.find(x=>x.s===c.pillars[0][0]),dr=rows.find(x=>x.s===c.pillars[2][0]);return {...c,yearPair:[yr.day,yr.night],dayPair:[dr.day,dr.night],yearMatches:c.targets.every(b=>[yr.day,yr.night].includes(b)),dayMatches:c.targets.every(b=>[dr.day,dr.night].includes(b)),observedPositionMatches:c.positions?.map(i=>c.pillars[i][1])??null}});
 const fixed=B.filter((b,i)=>mod(8-i)===i),used=[...new Set(rows.flatMap(x=>[x.day,x.night]))],excluded=B.filter(b=>!used.includes(b));
 const offsets=[...new Set(rows.map(x=>x.offset))].sort((a,b)=>a-b);
 const checks={pairTen:rows.every(x=>x.samePair),orderedFive:same.length===5,inverseFive:inverse.length===5,reflectionAll:rows.every(x=>x.reflect===8),reflectionInvolution:B.every((b,i)=>mod(8-mod(8-i))===i),fixedExclusion:fixed.join()==="辰,戌"&&excluded.join()===fixed.join(),uniqueAffine:maps.length===1&&maps[0].join()==="11,8",noUniformShift:offsets.join()==="6,8,10",halfYearOnlyOneYang:seasonal.filter(x=>x.upperIsYang).length===1,halfYearAllNight:seasonal.every(x=>x.upperIsNight),ziwuEquinox12:mismatch("ziwu","sun")===12,yinshenEquinox4:mismatch("yinshen","sun")===4,yearDiscriminator:cases.every(x=>x.yearMatches&&!x.dayMatches),dingPositions:cases[0].observedPositionMatches.join()==="亥,酉"};
 for(let [k,v] of Object.entries(checks))if(!v)throw Error(k);
 return {scope:"Textual anchor relations; later Tongxuan rules reused from GZ21. Conditional 24h equinox illustration, not actual calendar. Historical transmission unproven.",rows,maps,same,inverse,fixed,excluded,offsets,seasonal,time,mismatch:{ziwuSun:mismatch("ziwu","sun"),yinshenSun:mismatch("yinshen","sun")},cases,assertions:Object.keys(checks)};
}
console.log(JSON.stringify(run("子丑寅卯巳未申酉亥丑","申未午巳卯丑子亥酉未"),null,2));
