// GZ371 formal comparison, no personal divination
const mod=(x,n)=>(x%n+n)%n, C=["离","坤","兑","乾","坎","艮","震","巽"], F=["坎","乾","兑","坤","离","巽","震","艮"];
const A=a=>mod(a-1,8),B=a=>a<8?A(a):mod(a,8),D=a=>a>=8&&a%8===1&&a%10===1?0:B(a),fast=a=>a<10?A(a):mod(2*Math.floor(a/10)-1+a%10,8);
const cases=[[0,1,"离"],[0,10,"坤"],[0,20,"乾"],[0,30,"艮"],[0,40,"巽"],[0,50,"坤"],[0,60,"乾"],[0,70,"艮"],...[...Array(9)].map((_,i)=>[0,21+i,["坎","艮","震","巽","离","坤","兑","乾","坎"][i]]),[1,1,"坎"],[1,10,"乾"],...[...Array(8)].map((_,i)=>[1,11+i,["兑","坤","离","巽","震","艮","坎","乾"][i]]),...[...Array(7)].map((_,i)=>[1,20+i*10,["坤","巽","艮","乾","坤","巽","艮"][i]])];
let stats={plainVsB:0,plainVsD:0,shortcut:0};for(let a=1;a<=120;a++){stats.plainVsB+=A(a)===B(a);stats.plainVsD+=A(a)===D(a);stats.shortcut+=A(a)===fast(a)}
let unique=[...new Map(cases.map(x=>[x.slice(0,2).join(","),x])).values()];let hits=[A,B,D,fast].map(fn=>unique.filter(([s,a,g])=>(s?F:C)[fn(a)]===g).length);
const p=[[0,7,8,4,6,2,1,5,3],[0,7,3,5,1,2,6,4,8]];const best=p.map(v=>Math.max(...Array.from({length:81},(_,i)=>v.filter((x,j)=>x===mod(Math.floor(i/9)*j+i%9,9)).length)));
let total=0,same=0;for(let y=0;y<180;y++)for(let s=0;s<2;s++)for(let a=0;a<9;a++){total++;same+=p[s][a]===p[1-y%2][a]}
console.log(JSON.stringify({stats,unique:unique.length,hits,age35:{tib:C[A(35)],early:C[D(35)]},mewa:{p,best,total,same,example1978:mod(4-1+p[1][6],9)+1}},null,2));
