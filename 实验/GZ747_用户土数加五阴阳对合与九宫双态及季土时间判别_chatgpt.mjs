function run(){
 const L=[4,9,2,3,5,7,8,1,6],ring=[1,8,3,4,9,2,7,6],els=["水","火","木","金","土"],mod=(x,n)=>(x%n+n)%n,phase=n=>els[(n-1)%5],pol=n=>n%2?"阳":"阴",T=n=>1+mod(n-1+5,10),p=n=>n===10?4:L.indexOf(n),ck=[],ok=(name,b)=>{if(!b)throw Error(name);ck.push(name)};
 const pairs=Array.from({length:5},(_,i)=>{let a=i+1,b=a+5,pa=p(a),pb=p(b);return{element:phase(a),a,b,polA:pol(a),polB:pol(b),posA:pa,posB:pb,manhattan:Math.abs(pa%3-pb%3)+Math.abs(Math.floor(pa/3)-Math.floor(pb/3))}});
 ok("all preserve phase flip parity",Array.from({length:10},(_,i)=>i+1).every(n=>phase(n)===phase(T(n))&&pol(n)!==pol(T(n))&&T(T(n))===n));
 ok("four outer pairs adjacent",pairs.slice(0,4).every(x=>x.manhattan===1)&&pairs[4].manhattan===0);
 const m9=Array.from({length:9},(_,i)=>{let n=i+1,t=1+mod(n-1+5,9);return{n,t,phase:phase(n)===phase(t),flip:pol(n)!==pol(t)}});
 ok("nine modulus negative",m9.filter(x=>x.phase&&x.flip).length===4);
 const shifts=Array.from({length:10},(_,k)=>({k,success:Array.from({length:10},(_,i)=>i+1).filter(n=>phase(n)===phase(1+mod(n-1+k,10))&&pol(n)!==pol(1+mod(n-1+k,10))).length}));
 ok("unique translation",shifts.filter(x=>x.success===10).map(x=>x.k).join()==="5");
 const stem="甲乙丙丁戊己庚辛壬癸".split(""),encoded=[3,8,7,2,5,10,9,4,1,6],stemRows=stem.map((s,i)=>({stem:s,n:encoded[i],sameElementOpposite:stem[encoded.indexOf(T(encoded[i]))],stemAdd5:stem[(i+5)%10]}));
 ok("stem index distinction",stemRows.every(x=>x.sameElementOpposite!==x.stemAdd5));
 const pairEdges=pairs.slice(0,4).map(x=>[ring.indexOf(x.a),ring.indexOf(x.b)].sort((a,b)=>a-b)),edgeSet=new Set(pairEdges.map(x=>x.join()));
 const edgeSym=Array.from({length:8},(_,k)=>({k,kept:pairEdges.filter(e=>edgeSet.has(e.map(i=>mod(i+k,8)).sort((a,b)=>a-b).join())).length}));
 ok("ring parity matching",edgeSym.every(x=>x.kept===(x.k%2===0?4:0)));
 const countOrders=(seq)=>{const a=seq.flatMap(n=>Array(9).fill(n));return{seq,soil:a.filter(n=>phase(n)==="土").length,outer:a.filter(n=>phase(n)!=="土").length,soilSlots:seq.map((n,i)=>phase(n)==="土"?i:-1).filter(i=>i>=0),tailOverlap:a.slice(72).filter(n=>phase(n)==="土").length}};
 const orders=[countOrders([1,2,3,4,5,6,7,8,9,10]),countOrders([1,6,2,7,3,8,4,9,5,10]),countOrders([3,8,7,2,9,4,1,6,5,10])];
 ok("same totals differing timing",orders.every(x=>x.soil===18&&x.outer===72)&&orders[0].tailOverlap===9&&orders[1].tailOverlap===18);
 const allPlacements=[];for(let a=0;a<10;a++)for(let b=a+1;b<10;b++)allPlacements.push({a,b,overlap:9*(Number(a>=8)+Number(b>=8))});
 const hits=Object.fromEntries([0,9,18].map(k=>[k,allPlacements.filter(x=>x.overlap===k).length]));
 ok("soil placements",hits[0]===28&&hits[9]===16&&hits[18]===1);
 return{scope:"Hetu generation pair +5 modulo10, not Luo Shu palace element labels. Projection 10->9 by identifying 5 and 10 is conditional; no native 9-day schedule established. Equal slot durations diagnostic. Stem conversion using standard element/parity as test, not historical numeric assignment.",checks:ck,L,ring,pairs,m9,shifts,stemRows,edgeSym,orders,allPlacements,hits};
}
console.log(JSON.stringify(run(),null,2));
