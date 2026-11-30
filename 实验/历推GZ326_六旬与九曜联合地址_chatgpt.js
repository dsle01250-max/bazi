const N=(x,m)=>((x%m)+m)%m;
const pairs=new Map(),triples=new Map(),withage=new Set();
for(let q=0;q<6;q++)for(let a=1;a<=180;a++){
let M=N(a+1+10*q,60),F=N(9-a+10*q,60),R=N(a-1,9)+1;
let k=[M,F].join(","),l=[M,F,R].join(",");
pairs.set(k,(pairs.get(k)||0)+1);triples.set(l,(triples.get(l)||0)+1);withage.add([M,F,R,N(a-1,60)].join(","));
}
const years=[[924,5,7],[978,2,1],[982,7,5],[986,3,9]].map(([y,m,f])=>[y,m,f,1+N(1-(y-978),9),1+N(y-978,9)]);
const output={pairs:pairs.size,pairMultiplicity:[...new Set(pairs.values())],triples:triples.size,tripleMultiplicity:[...new Set(triples.values())],withage:withage.size,years,solar:[5,14,41,50,59,68,77,86,95].filter(a=>N(a-1,9)===4).length,ages:[1,8,16,24,32,40,56,64,72,81,48,96,104,107,120].map(a=>[a,a===1||a%8===0,(a-1)%8===0])};
console.log(JSON.stringify(output,null,2));