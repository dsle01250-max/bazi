function experiment(){
 const a=n=>1+((n-1)%9+9)%9, mod=(n,m)=>(n%m+m)%m,checks=[];
 function check(name,v){if(!v)throw Error(name);checks.push(name)}
 const cases=[1,-1].map(d=>{
 const s=d===1?1:9,e=d===1?9:1;
 const rows=Array.from({length:241},(_,n)=>({n,jiazi:n%60,Tnormalized:n===240?e:a(s+d*n),Ji:n===240?e:a(s+d*n+(n>=180?d:0)),JP:n>=210?a(e-d*(n-240)):a(s+d*n)}));
 const keys=["Tnormalized","Ji","JP"],pairs=keys.flatMap((x,i)=>keys.slice(i+1).map(y=>({x,y,equal:rows.slice(0,240).filter(r=>r[x]===r[y]).length})));
 const counts=Object.fromEntries(keys.map(k=>[k,new Set(rows.slice(0,240).map(r=>`${r.jiazi},${r[k]}`)).size]));
 const exceptions=Object.fromEntries(keys.map(k=>[k,rows.slice(1).map((r,i)=>({n:r.n,delta:mod(r[k]-rows[i][k],9)})).filter(r=>!([1,8].includes(r.delta)))]));
 check("pairwise "+d,pairs.map(p=>p.equal).join()==="180,213,183");
 check("information "+d,Object.values(counts).join()==="180,240,200");
 check("boundary "+d,exceptions.Tnormalized.length===1&&exceptions.Tnormalized[0].n===240&&exceptions.Ji.length===2&&exceptions.Ji[0].n===180&&exceptions.Ji[1].n===240&&exceptions.JP.length===1&&exceptions.JP[0].n===210&&exceptions.JP[0].delta===0);
 check("Ji summer/winter starts "+d,rows[180].Ji===(d===1?2:8)&&rows[239].Ji===(d===1?7:3));
 return {d,rows,pairs,counts,exceptions}
 });
 const ts=[4,7,1,4,7,1,4,7,1,4,7,1],ph=[7,1,4,7,1,4,7,1,4,7,1,4];
 const lunar=Array.from({length:360},(_,i)=>{let m=Math.floor(i/30)+1,D=i%30+1;return {m,D,T:a(ts[m-1]+D-1),P:a(ph[m-1]+D-1),jT:a(D+3*(1+mod(m+1,12))),jP:a(D+3*(1+mod(m+3,12)))}}); 
 check("printed lunar month table same native slope but T offset3, P same with respective animal mapping",lunar.every(r=>r.T===a(r.jT+3)&&r.P===r.jP));
 check("printed six fifth example",lunar.find(r=>r.m===6&&r.D===5).T===5);
 const drift={year:365.25,base:360,elevenHalf:11.5*5.25,oneHundredThree:103*5.25,nineLeap:9*60,residual:103*5.25-9*60,hours:360*12,sexagenaryHours:360*12/60};
 check("drift and hour clock",drift.residual===.75&&drift.sexagenaryHours===72);
 return {scope:"Equal anchor conditional 240-day comparison only; Tnormalized = actual T minus 4; Ji textual internal rule not universal historical anchor selection; JP modern rule. n=0..239 counted, n=240 next start shown. Lunar nominal labels not physical days.",cases,lunar,drift,checks};
}
console.log(JSON.stringify(experiment(),null,2));
