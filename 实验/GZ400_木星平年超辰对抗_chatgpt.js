// GZ400: node compatible integer-year structural tests. Not historical epoch alignment.
const mod=(a,n)=>((a%n)+n)%n;
const I=n=>n+Math.floor((44*n+8589)/3750), C=n=>Math.floor(145*n/144), T=n=>n+Math.floor(n/84);
const out={};
for(const N of [60,144,500,1000,2000,10000]){
  out[N]={};
  for(const [label,F] of [["Han",C],["Tang84proxy",T]])for(const m of [12,60]){
    const hist=Array(m).fill(0);
    for(let n=0;n<N;n++)hist[mod(I(n)-F(n),m)]++;
    out[N][label+"-"+m]={max:Math.max(...hist),offset:hist.indexOf(Math.max(...hist)),sameZero:hist[0]};
  }
}
out.skips={};for(const [label,F] of [["India",I],["Han",C],["Tang84proxy",T]]){out.skips[label]=[];for(let n=0;n<1000;n++)if(F(n+1)-F(n)===2)out.skips[label].push(n+1)}
const a=[2,3,2,2,3,2,2,3,2,2,3,2],b=[2,2,2,2,3,2,2,2,2,2,3,3];
out.rot=[];for(const e of [1,-1])for(let k=0;k<12;k++)out.rot.push({e,k,same:a.filter((v,i)=>v===b[mod(k+e*i,12)]).length});
let eq=0,quarterEq=0;for(let j=0;j<60;j++){const x=9*(j%12),y=mod(9*j+Math.floor(j/12),108);if(x===y)eq++;if(Math.floor(x/4)===Math.floor(y/4))quarterEq++}
out.verse22={quarterEqual:eq,mansionEqual:quarterEq};out.grid={unique:new Set(Array.from({length:60},(_,n)=>[n%12,n%5].join(","))).size,sameRow:Array.from({length:60},(_,n)=>n%12===Math.floor(n/5)).filter(Boolean).length};
out.periods={I:112500,C:1728,T:1008,jointIC:5400000};out.impliedRevolution=[12*3750/3794,12*144/145,12*84/85];
console.log(JSON.stringify(out,null,2));