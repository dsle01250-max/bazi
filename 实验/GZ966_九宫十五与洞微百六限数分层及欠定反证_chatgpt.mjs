// GZ966 source transcription and relaxed exact DP
function experiment(){
const checks=[],ck=(n,x)=>{if(!x)throw Error(n);checks.push(n)};
const names=["命","相貌","福德","官禄","迁移","疾厄","妻妾","奴仆","子孙","田宅","兄弟","财帛"],half=[30,20,22,30,16,14,22,9,9,9,10,10],star=[null,20,22,30,16,14,22,9,9,9,10,10];
const rows=names.map((name,i)=>({name,years:half[i]/2,halfYears:half[i],otherSource:star[i]===null?null:star[i]/2,numeralDeficit:(30-half[i])/2}));const sum=half.reduce((a,b)=>a+b,0),max=rows.filter(x=>x.years===15).map(x=>x.name),rise=rows.slice(1).flatMap((x,i)=>x.years>rows[i].years?[{from:rows[i].name,to:x.name,a:rows[i].years,b:x.years}]:[]);
function count(n,total,min,max){let dp=Array(total+1).fill(0n);dp[0]=1n;for(let j=0;j<n;j++){let next=Array(total+1).fill(0n);for(let k=0;k<=total;k++)for(let v=min;v<=max&&k+v<=total;v++)next[k+v]+=dp[k];dp=next}return dp[total]}
const candidateCounts={first15OthersBelow15:count(11,171,1,29).toString(),firstAndOffice15OthersBelow15:count(10,141,1,29).toString()};
const witness=half.slice();witness[1]+=1;witness[2]-=1;
const deficit=rows.reduce((a,b)=>a+b.numeralDeficit,0);
const symbolic={generativeSum:1+2+3+4+5,magicConstant:15,dayNumeral:12*15,halfYearNominal:180,sexSum:8+7,physiologyNumerals:[2*8,2*7],limitYears:sum/2,meanLimitYears:sum/24};
ck("sum201half",sum===201);ck("100point5",sum/2===100.5);ck("elevenParallel",rows.filter(x=>x.otherSource!==null&&x.otherSource===x.years).length===11);ck("two15",max.join(",")==="命,官禄");ck("later15Counterexample",rows[3].years===15);ck("fude11",rows[2].years===11);ck("fourRises",rise.length===4);ck("numeralDeficit",deficit===79.5);ck("180Nominal",symbolic.dayNumeral===180&&symbolic.sexSum===15);ck("physiology16and14",symbolic.physiologyNumerals.join(",")==="16,14");ck("uniformScalingNotVector",new Set(half).size===7);ck("manyFirstOnly",BigInt(candidateCounts.first15OthersBelow15)>1n);ck("manyTwoMax",BigInt(candidateCounts.firstAndOffice15OthersBelow15)>1n);ck("sameTotalAlternate",witness.reduce((a,b)=>a+b,0)===sum&&witness[0]===30&&witness[3]===30&&witness.join(",")!==half.join(","));ck("alternateOtherUnder15",witness.every((x,i)=>i===0||i===3?x===30:x>0&&x<30));
return{round:"GZ966",scope:"Numerals and typed units. Ordered positive half-year vectors are deliberately relaxed formal alternatives, not historically admissible limit tables. No prediction, calendar, or source genealogy inferred. Initial assertion of three rises failed; corrected to four.",rows,sumHalfYears:sum,totalYears:sum/2,max,rise,candidateCounts,witness,symbolic,deficitNumeralOnly:deficit,assertions:checks};
}
console.log(JSON.stringify(experiment(),null,2));
