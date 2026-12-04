// Frozen prior source groups and final nine-grid.
function run(p,q){
const sum=a=>a.reduce((x,y)=>x+y,0);
const grid=q.counters.grid.flat(),coords=n=>[grid.indexOf(n)%3,Math.floor(grid.indexOf(n)/3)];
const gen=[1,2,3,4,5].map(n=>({input:n,parameter:5,output:n+5,inputParity:n%2,outputParity:(n+5)%2,visible9:n<5}));
const hidden={base:sum(gen.map(x=>x.input)),fourOutputs:sum(gen.slice(0,4).map(x=>x.output)),fiveOutputs:sum(gen.map(x=>x.output)),nine:45,ten:55,dayan:50,used:49};
const routes=[["水","坎","乾",1,6],["火","离","巽",9,4],["木","震","艮",3,8],["金","兑","坤",7,2]];
const native=q.counters.orig.map(x=>({name:x[0],source:x[1],target:x[2],weight:x[3]}));
const spatial=routes.map(([name,from,to,s,t])=>{const n=native.find(x=>x.name===name);const a=coords(s),z=coords(t);return {name,from,to,s,t,nativeTarget:n.target,same:n.target===t,delta:[z[0]-a[0],z[1]-a[1]]};});
const pairs=gen.slice(0,4).map(x=>{let a=coords(x.input),z=coords(x.output);return {from:x.input,to:x.output,delta:[z[0]-a[0],z[1]-a[1]],manhattan:Math.abs(z[0]-a[0])+Math.abs(z[1]-a[1])};});
const ring=[1,8,3,4,9,2,7,6],mod=(x,m)=>(x%m+m)%m;const ringPair=pairs.map(x=>({...x,offset:mod(ring.indexOf(x.to)-ring.indexOf(x.from),8)}));
const transforms=Array.from({length:8},(_,k)=>({k,match:gen.slice(0,4).filter(x=>{let a=coords(x.input).map(v=>v-1);if(k>=4)a[0]=-a[0];for(let i=0;i<k%4;i++)a=[-a[1],a[0]];let z=coords(x.output).map(v=>v-1);return a[0]===z[0]&&a[1]===z[1];}).length}));
const schemes=[360,365.25,375].map(Y=>({Y,one:Y/5,quarter:Y/4,soilQuarter:Y/20,soilHalf:Y/40,nonSoilHalf:Y/10,nominalRatio:Y/360}));
const zhu={reported:75,impliedDisjointTotal:375,excessVs360:15,excessVs36525:9.75,perQuarterIfEven:18.75,halfIfEven:9.375,normalizedTo360:75*360/375,possibleOverlapIfYear36525:9.75};
const checks=[gen.every(x=>x.outputParity!==x.inputParity),hidden.base===15,hidden.fourOutputs===30,hidden.fiveOutputs===40,hidden.base+hidden.fourOutputs===45,hidden.base+hidden.fiveOutputs===55,hidden.ten-5===50,hidden.dayan-1===49,ringPair.every(x=>x.manhattan===1),ringPair.every(x=>x.offset===(x.from%2?7:1)),transforms.every(x=>x.match===0),spatial.filter(x=>x.same).length===1,p.nativeWeights.every(x=>x===9),native.find(x=>x.name==="土").target===4,schemes.every(x=>x.one+x.soilQuarter===x.quarter),zhu.normalizedTo360===72];if(!checks.every(Boolean))throw Error(JSON.stringify({checks,pairs,transforms,spatial}));return {scope:"Liu Mu arithmetic and named trigram functions; geometric final-nine read is a separate diagnostic, not the textual pre-interaction orientation. 75-day Zhu Zhen phrase kept literal; 375 is conditional equal disjoint sum, not his historical year. No day reading inferred.",checks:checks.length,gen,hidden,spatial,pairs:ringPair,transforms,schemes,zhu};}
const p={"nativeWeights":[9,9,9,9,9]},q={"counters":{"grid":[[4,9,2],[3,5,7],[8,1,6]],"orig":[["水",1,8,8],["木",3,6,6],["土",5,4,4],["金",7,2,2],["火",9,null,0]]}};
console.log(JSON.stringify(run(p,q),null,2));
