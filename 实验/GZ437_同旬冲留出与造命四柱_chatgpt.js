// GZ437: frozen GZ436 boundary model, plan-level holdout. Primary reading of 选择要略 table, not inferred formula. Correct month stem uses (branch-2) mod12 (寅起), including 子丑 wrap.
function run(){
const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",N="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水",R=n=>Array.from({length:n},(_,i)=>i),mod=(x,n=60)=>(x%n+n)%n,name=j=>S[mod(j,10)]+B[mod(j,12)],idx=x=>{const j=R(60).find(i=>name(i)===x);if(j===undefined)throw Error(x);return j},ny=x=>N[Math.floor(idx(x)/2)],cycle="木火土金水";
const table="辛丑|辛巳|丙午|甲午 甲戌|癸未 癸酉|甲辰 己未|壬戌|己亥|丁巳|辛巳 辛丑|戊子|乙未|丁丑|癸未|甲辰 丙午|丁亥 己未|戊辰 戊戌|己未|壬寅|甲申|壬辰|丙子|甲子|丁亥 丁巳|己卯|丁未|丙申|辛未|壬申|甲午|丁酉 庚子|丙子 丙申|乙丑|丁酉|癸亥|辛未|乙未|壬子|甲辰|丁巳 丙辰|庚辰|丙子|丁巳 丁亥|己未|庚戌|庚申|辛丑|辛亥|乙亥|丁亥 甲寅|癸巳 癸未|戊子 丙辰|甲辰 甲申|庚子|辛未|丙戌|辛巳 辛酉|庚辰|辛酉 辛丑|丙寅".split("|").map(x=>x.split(" ").map(idx));
const raw=[
["1800初择","hold","丙子","丙午","壬午","丁丑","辰",null,null,null],
["1800改择","hold","甲申","甲寅","戊寅","壬辰","辰","庚申 戊子 甲申 戊辰","木火水木",null],
["1821","train","庚申","庚寅","甲寅","辛巳 辛酉","丑","辛巳 丁酉 庚申 丁丑","金火木水","癸酉"],
["1823","hold","丁卯","丁酉","癸酉","甲午 甲戌","巳",null,null,"庚寅"],
["1830","train","己丑","己未","癸未","丁未","子","庚寅 乙酉 己丑 甲子","木水火金","己巳"],
["1835初择","hold","乙卯","乙酉","辛酉","戊子 丙辰","申","乙未 辛巳 乙卯 甲申","金金水水","庚戌"],
["1835改择","hold","戊申","戊寅","壬寅","庚戌","卯","乙未 辛巳 戊申 乙未","金金土水","庚戌"],
["1846","hold","甲辰","甲戌","庚戌","庚辰",null,"丙午 乙未 甲辰 壬申","水金火金",null],
["1849","train","壬辰","壬戌","丙戌","壬申","丑","己酉 丙子 壬辰 辛丑","土水水土","丁亥"],
["1855","train","戊戌","戊辰","壬辰","癸亥","寅","乙卯 丁亥 戊戌 甲寅","水土木水","庚寅"],
["1856","hold","乙未","乙丑","辛丑","丙子 丙申","申","丙辰 己亥 乙未 甲申","土木金水","庚戌","坐"],
["1863","hold","癸丑","癸未","丁未","丁亥 甲寅","寅","癸亥 戊午 癸丑 甲寅","水火木水","庚寅"],
["1878","hold","甲子","甲午","庚午","辛丑","寅","戊寅 壬戌 甲子 丙寅","土水金火","丁酉"],
["1890","train","丙寅","丙申","壬申","丙午","卯","庚寅 丙戌 丙寅 辛卯","木土火木","戊辰"]
];
const rows=raw.map(([id,set,day,opp,sc,call,hour,pillars,reported,birth,type="生"])=>{
const j=idx(day),k=idx(sc),r=j%10,strict=r<4?mod(j+6):r>=6?mod(j-6):null,extended=mod(j+(r<4?6:-6)),calls=call.split(" ").map(idx),pred=table[j],exactCall=pred.length===calls.length&&calls.every(x=>pred.includes(x));let p=null;
if(pillars){const [y,m,d,h]=pillars.split(" "),a=idx(y),b=idx(m),c=idx(d),e=idx(h),expectedMS=mod(2*(a%5)+2+mod(b%12-2,12),10),expectedHS=mod(2*(c%5)+e%12,10);p={pillars,reported,computed:[y,m,d,h].map(ny).join(""),yearMonth:b%10===expectedMS,dayHour:e%10===expectedHS,dayMatches:d===day,hourMatches:hour===null?null:B[e%12]===hour,expectedHour:hour===null?null:R(60).filter(x=>x%12===B.indexOf(hour)&&x%10===mod(2*(c%5)+B.indexOf(hour),10)).map(name)[0]}}
return {id,set,day,opp,sc,strict:strict===k,extended:extended===k,strictPred:strict===null?null:name(strict),extendedPred:name(extended),delta:mod(k-j+30)-30,opposite:mod(j+30)===idx(opp),call,type,tableCall:pred.map(name),exactCall,p,birth,birthN:birth?ny(birth):null,dayN:ny(day),incomingControl:birth?mod(cycle.indexOf(ny(day))-cycle.indexOf(ny(birth)),5)===3:null,outgoingControl:birth?mod(cycle.indexOf(ny(day))-cycle.indexOf(ny(birth)),5)===2:null}
});
const summarize=a=>({n:a.length,strict:a.filter(x=>x.strict).length,extended:a.filter(x=>x.extended).length,opposite:a.filter(x=>x.opposite).length,exactCall:a.filter(x=>x.exactCall).length});
const freq=R(60).map(j=>table.filter(xs=>xs.includes(j)).length),ps=rows.filter(x=>x.p),birth=rows.filter(x=>x.birth);
const out={rows,train:summarize(rows.filter(x=>x.set==="train")),hold:summarize(rows.filter(x=>x.set==="hold")),holdBoundary:summarize(rows.filter(x=>x.set==="hold"&&[4,5].includes(idx(x.day)%10))),table:{n:table.length,edges:table.flat().length,one:table.filter(x=>x.length===1).length,two:table.filter(x=>x.length===2).length,uniqueTargets:freq.filter(x=>x>0).length,preimageDistribution:Object.fromEntries(R(Math.max(...freq)+1).map(n=>[n,freq.filter(x=>x===n).length])),shiftBest:Math.max(...R(60).map(d=>table.filter((xs,j)=>xs.includes(mod(j+d))).length))},pillars:{n:ps.length,elementCells:ps.reduce((a,x)=>a+[...x.p.reported].filter((e,i)=>e===x.p.computed[i]).length,0),yearMonth:ps.filter(x=>x.p.yearMonth).length,dayHour:ps.filter(x=>x.p.dayHour).length,hourKnown:ps.filter(x=>x.p.hourMatches!==null).length,hourMatch:ps.filter(x=>x.p.hourMatches===true).length,failures:ps.filter(x=>!x.p.dayHour||!x.p.yearMonth||x.p.hourMatches===false||x.p.reported!==x.p.computed)},birth:{n:birth.length,incomingControl:birth.filter(x=>x.incomingControl).length,outgoingControl:birth.filter(x=>x.outgoingControl).length}};
if(out.hold.extended!==8||out.holdBoundary.extended!==1||out.table.edges!==78||out.pillars.yearMonth!==12||out.pillars.elementCells!==47||out.birth.incomingControl!==0)throw Error("regression");
return out;
}
console.log(JSON.stringify(run(),null,2));
