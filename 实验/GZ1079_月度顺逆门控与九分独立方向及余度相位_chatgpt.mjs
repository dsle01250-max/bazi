function run(){
 const mod=(x,n)=>(x%n+n)%n,L=["Mars","Venus","Mercury","Moon","Sun","Mercury","Venus","Mars","Jupiter","Saturn","Saturn","Jupiter"];
 const rows=[];for(let s=0;s<12;s++)for(const x of [7.5,22.5]){const mode=s%3===0?"cardinal":s%3===1?"fixed":"mutable",d=mode==="fixed"||(mode==="mutable"&&x<15)?1:-1;let seq=[];for(let m=0;m<12;m++){const p=mod(s+d*m,12),q=mod(s+m,12);seq.push({m,p,q,same:p===q,lordSame:L[p]===L[q],ninthSame:L[mod(9*p,12)]===L[mod(9*q,12)]})}rows.push({s,x,mode,d,seq})}
 const summarize=group=>({rows:group.length,sign:group.flatMap(z=>z.seq).filter(z=>z.same).length,ordinaryLord:group.flatMap(z=>z.seq).filter(z=>z.lordSame).length,ninthLord:group.flatMap(z=>z.seq).filter(z=>z.ninthSame).length});
 const directions={forward:summarize(rows.filter(z=>z.d===1)),backward:summarize(rows.filter(z=>z.d===-1)),all:summarize(rows)};
 const residual=[];for(let f=0;f<12;f++){let exact=0,planet=0,byMonth=[];for(let q=0;q<108;q++){let a=0,b=0;for(let t=0;t<108*12;t++){const u=mod(q+Math.floor((t+f)/12),108),v=mod(q+Math.floor(t/12),108);a+=+(u===v);b+=+(L[u%12]===L[v%12])}exact+=a;planet+=b;byMonth.push({q,a,b})}residual.push({f,exact,planet,total:108*108*12,phaseSeconds:f*292200/12,byMonth})}
 const first=rows.find(z=>z.s===2&&z.x===7.5),second=rows.find(z=>z.s===2&&z.x===22.5);
 const checks={total:rows.length===24&&directions.all.sign===168,forward:directions.forward.rows===12&&directions.forward.sign===144,backward:directions.backward.rows===12&&directions.backward.sign===24,ninth:directions.all.ninthLord===216,mutableGate:first.d===1&&second.d===-1,signOpposite:rows.filter(z=>z.d===-1).every(z=>z.seq.filter(v=>v.same).map(v=>v.m).join()==="0,6"),residualZero:residual[0].exact===residual[0].total,residualLinear:residual.every(z=>z.exact===108*108*(12-z.f)),planetBound:residual.every(z=>z.planet>=z.exact),sameDegreeShift:residual[6].exact===residual[6].total/2};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {checks,rows,directions,residual};
}
console.log(JSON.stringify(run(),null,2));
