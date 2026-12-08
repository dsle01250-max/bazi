function experiment(){
const mod=(x,n=12)=>((x%n)+n)%n;
const build=b=>1+mod(b-2),general=b=>1+mod(11-b);
const rows=[{god:"太乙",b:5,anchor:2,month:4,year:0},{god:"徵明",b:11,anchor:2,month:10,year:-1}].map(x=>({...x,build:build(x.b),general:general(x.b),r:mod(x.b-x.anchor),delta:12*x.year+x.month-1}));
const aliases=Array.from({length:12},(_,b)=>({b,build:build(b),general:general(b)}));
const lifts=[];for(let m=1;m<=12;m++)for(let t=1;t<=12;t++){let forward=mod(t-m),backward=-mod(m-t);lifts.push({m,t,forward,backward,forwardStrict:forward||12,backwardStrict:backward||-12});}
const annual={b:11,observed:2,build:build(11),general:general(11),inclusiveSameAnchor:1};
const gateCounts=Array(5).fill(0);for(let y=0;y<12;y++)for(let m=0;m<12;m++)for(let d=0;d<12;d++)for(let h=0;h<12;h++)gateCounts[[y,m,d,h].filter(x=>x===0).length]++;
const tests={monthBuild:rows.every(x=>x.build===x.month),monthGeneral:rows.every(x=>x.general!==x.month),differentR:rows[0].r!==rows[1].r,symmetric:rows[0].delta===-rows[1].delta&&rows[0].delta===3,noAlias:aliases.every(x=>x.build!==x.general),allLifts:lifts.length===144&&lifts.every(x=>mod(x.m+x.forward-1)+1===x.t&&mod(x.m+x.backward-1)+1===x.t),strictDiff:lifts.filter(x=>x.forward!==x.forwardStrict||x.backward!==x.backwardStrict).length===12,annualException:![annual.build,annual.general,annual.inclusiveSameAnchor].includes(annual.observed),gateCount:gateCounts.reduce((a,b)=>a+b,0)===20736,gateMulti:gateCounts.slice(2).reduce((a,b)=>a+b,0)===771};
if(!Object.values(tests).every(Boolean))throw Error(JSON.stringify({tests,gateCounts}));
return {rows,aliases,annual,lifts,gateCounts,tests};
}
console.log(JSON.stringify(experiment(),null,2));
