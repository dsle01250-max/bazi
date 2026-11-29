function experiment(){
 const mod=(x,n)=>((x%n)+n)%n;
 const F=(y,b)=>mod(2*y+2+mod(b-2,12),10), H=(d,b)=>mod(2*d+b,10);
 const E=s=>Math.floor(s/2), A="火孛木金土月水炁計羅".split("");
 const L=[2,3,5,6,5,6,8,9,11,0], R=[2,4,5,7,5,7,8,10,11,1], P=[2,11,3,10,1,0,4,9,5,8];
 let derivation=0,translation=0,same=0;
 for(let s=0;s<10;s++){const c=mod(s+2,5);derivation+=+(mod(E(F(s,2))+1,5)===c&&mod(E(H(s,0))+2,5)===c);
 for(let b=0;b<12;b++){translation+=+(F(s,b)===H(s+1,mod(b-2,12)));same+=+(F(s,b)===H(s,b));}}
 const matchByDelta=[], bothByDelta=[];
 for(let k=0;k<5;k++){let one=0,both=0;for(let b=0;b<12;b++){let c=mod(b+3,12);one+=+(F(0,b)===H(k,b));both+=+(F(0,b)===H(k,b)&&F(0,c)===H(k,c));}matchByDelta.push(one);bothByDelta.push(both);}
 let totals={n:0,stem:0,tianyuan:0,tianjing:0,renyuan:0,joint:0};
 for(let y=0;y<60;y++)for(let d=0;d<60;d++)for(let b=0;b<12;b++){let c=mod(b+3,12),f=F(y,b),h=H(d,b),g=F(y,c),j=H(d,c);totals.n++;totals.stem+=+(f===h);totals.tianyuan+=+(A[f]===A[h]);totals.tianjing+=+(E(f)===E(h));totals.renyuan+=+(E(g)===E(j));totals.joint+=+(A[f]===A[h]&&E(g)===E(j));}
 let collisions={};R.forEach((b,s)=>(collisions[b]??=[]).push(s));
 let parity=R.filter((b,s)=>b%2===s%2).length;
 let compare=[];for(let sign of [1,-1])for(let c=0;c<12;c++)compare.push({sign,c,hit:R.filter((b,s)=>mod(sign*b+c,12)===P[s]).length});
 const example=(y,b)=>({palaceStem:F(y,b),star:A[F(y,b)],palaceElement:E(F(y,b)),officialStem:F(y,mod(b+3,12)),humanElement:mod(E(F(y,mod(b+3,12)))-2,5)});
 let res={derivation,translation,same,matchByDelta,bothByDelta,totals,collisions,parity,lodgingRule:R.every((b,s)=>b===mod(L[s]+s%2,12)),Pmatches:R.filter((b,s)=>b===P[s]).length,best:Math.max(...compare.map(x=>x.hit)),example:{birthYear:example(2,7),advancedYear:example(3,7)}};
 if(derivation!==10||translation!==120||same!==100||totals.n!==43200||totals.stem!==8640||totals.joint!==5760||parity!==5)throw Error(JSON.stringify(res));return res;
}
console.log(JSON.stringify(experiment(),null,2));
