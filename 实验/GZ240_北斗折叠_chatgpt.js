const calc=()=>{
const m=(a,n)=>(a%n+n)%n,P=b=>Math.min(m(b,12),12-m(b,12));
const bs=[..."子丑寅卯辰巳午未申酉戌亥"],stars=["贪狼","巨门","禄存","文曲","廉贞","武曲","破军"];
const rows=Array.from({length:12},(_,b)=>[0,1].map(sex=>{const e=b%2===sex?1:-1,Y=m(b+6+e,12);return {b,branch:bs[b],sex:sex===0?"男":"女",e,Y,yuan:bs[Y],natal:P(b),star:P(Y),pair:[stars[P(b)],stars[P(Y)]],sum:P(b)+P(Y),inclusive:m(b+(e===1?8:6)-1,12)===Y}})).flat();
const group={};for(const a of rows)(group[a.pair.join("/") ]??=[]).push([a.branch,a.sex]);
const alone={};for(const a of rows)(alone[stars[a.star]]??=[]).push([a.branch,a.sex]);
const src=[{b:0,sex:"男",Y:7,star:5},{b:1,sex:"男",Y:6,star:6}];
return {rows,group,alone,uniquePairs:Object.keys(group).length,pairMultiplicities:Object.values(group).map(x=>x.length),sumCounts:Object.fromEntries([5,7].map(s=>[s,rows.filter(a=>a.sum===s).length])),inclusiveMatches:rows.filter(a=>a.inclusive).length,sourceMatches:src.filter(s=>rows.some(a=>a.b===s.b&&a.sex===s.sex&&a.Y===s.Y&&a.star===s.star)).length,reflectionMatches:rows.filter(a=>rows.some(z=>z.b===m(-a.b,12)&&z.sex!==a.sex&&z.natal===a.natal&&z.star===a.star)).length,fixedSexPairs:[0,1].map(s=>new Set(rows.filter(a=>a.sex===(s===0?"男":"女")).map(a=>a.pair.join("/"))).size),distinctY: new Set(rows.map(a=>a.Y)).size};
};
console.log(JSON.stringify(calc(),null,2));
