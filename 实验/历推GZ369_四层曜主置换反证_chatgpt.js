// GZ369: formal arithmetic, not historical calendar
const mod=x=>(x%7+7)%7, mul=[3,2,1,3], map=new Map(), per=[0,0,0,0], same=[0,0,0,0];let N=0;
for(let y=0;y<7;y++)for(let m=0;m<12;m++)for(let d=0;d<30;d++)for(let h=0;h<12;h++){
 const A=360*y+30*m+d,B=12*y+m,C=[y,B,A,12*A+h].map(mod),I=[3*y,2*B,A,A+10*h].map(mod);
 N++;for(let k=0;k<4;k++){per[k]+=mod(mul[k]*C[k])===I[k];same[k]+=C[k]===I[k]}
 const key=C.join("");map.set(key,(map.get(key)||0)+1);
}
const rows=[...map].map(([s,n])=>{const c=[...s].map(Number);return {c,i:c.map((x,k)=>mod(x*mul[k])),n}});
let best={all:0,total:0},bestAll=[],bestTotal=[];
function perm(p,left){if(left.length){for(const x of left)perm([...p,x],left.filter(z=>z!==x));return}
 let all=0,total=0;for(const row of rows){let k=0;for(let j=0;j<4;j++)k+=p[row.c[j]]===row.i[j];all+=(k===4)*row.n;total+=k*row.n}
 if(all>best.all){best.all=all;bestAll=[p]}else if(all===best.all)bestAll.push(p);
 if(total>best.total){best.total=total;bestTotal=[p]}else if(total===best.total)bestTotal.push(p);
}
perm([],Array.from({length:7},(_,i)=>i));
let c=0,r=0,perU=Array(7).fill(0);for(let n=0;n<420;n++)for(let h=0;h<12;h++){let u=Math.floor(n/60),i=mod(n+10*h),x=12*n+h;c+=mod(3*x)===i;r+=mod(3*(x+12*u))===i;perU[u]+=mod(3*(x+12*u))===i}
let four=[0,0];for(let y=0;y<28;y++){let A=Math.floor(365.25*y);four[0]+=mod(A)===mod(3*y);four[1]+=mod(A)===mod(y)}
console.log(JSON.stringify({N,per,same,keys:rows.length,best,bestAll,bestTotal,c,r,perU,four},null,2));
