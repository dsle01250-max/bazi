// GZ234/GZ235, run node thisfile.js; no dependency
const mod=(a,n)=>(a%n+n)%n, sets={}, fixed=[], phases=[];
for(let b=0;b<12;b++){let s=mod(10-b,12),q=mod(1-b,3);for(let j=0;j<9;j++)if(mod(9*s+j,12)===s)fixed.push({b,s,j,q,pass:Math.floor(j/3)===q});for(let t=0;t<3;t++){let a=Array.from({length:3},(_,i)=>mod(9*s+3*t+i,12)).join(",");(sets[a]??=[]).push([b,t]);}}
for(let d of [-1,1])for(let c=0;c<12;c++){let count=0;for(let b=0;b<12;b++)if(mod(d*b+c,3)===mod(1-b,3))count++;phases.push({d,c,count});}
const east=["Fish","Leviathan","Dragon","Badger","Hare","Hedgehog","Tiger","Wildcat","Fu"];
console.log(JSON.stringify({fixed,triples:sets,phases,east,eastRetained:east.slice(1,-1),eastZodiacPositions:[2,4,6],drekkanaFixedMatches:4},null,2));
