function experiment(){
 const mod=x=>((x%12)+12)%12,w=b=>9-(mod(b)%6);
 const rows=Array.from({length:12},(_,b)=>{let m=mod(10-b),f=mod(4-b),u=mod(2+m),v=mod(8+f),x=w(u),y=w(2);return {b,m,f,u,v,x,y,S:x+y,M:2*(x+y),P:x*y,wrongMale:mod(2-m),wrongFemale:mod(8-f)}});
 const groups=Object.fromEntries([...new Set(rows.map(z=>z.S))].sort((a,b)=>a-b).map(s=>[s,rows.filter(z=>z.S===s).map(z=>z.b)]));
 const keys=["S","M","P"],sets=Object.fromEntries(keys.map(k=>[k,[...new Set(rows.map(z=>z[k]))].sort((a,b)=>a-b)]));
 const overlaps=keys.flatMap((a,i)=>keys.slice(i+1).map(b=>({a,b,values:sets[a].filter(x=>sets[b].includes(x))})));
 const stages=[{state:"王候选10",k:10},{state:"王候选20",k:20},{state:"相",k:2},{state:"休",k:1},{state:"囚死",k:0.5}].map(z=>({...z,addCommutes:rows.every(r=>z.k*r.x+z.k*r.y===z.k*r.S),productCommutes:rows.every(r=>z.k*r.x*z.k*r.y===z.k*r.P)}));
 const inverse={addressMatches:rows.filter(r=>r.wrongMale===r.u&&r.wrongFemale===r.v).map(r=>r.b),weightMatches:rows.filter(r=>w(r.wrongMale)===r.x&&w(r.wrongFemale)===r.x).map(r=>r.b)};
 const tests={bothSex:rows.every(r=>r.u===r.v&&r.u===mod(-r.b)),rotation:rows.every(r=>mod(r.m-r.f)===6),fixedWeight:rows.every(r=>r.y===7&&w(8)===7),sixGroups:Object.values(groups).length===6&&Object.values(groups).every(g=>g.length===2),opposite:rows.every(r=>r.S===rows[mod(r.b+6)].S&&r.P===rows[mod(r.b+6)].P),example:rows[0].S===16&&rows[0].M===32&&rows[0].P===63,linear:rows.every(r=>r.M===2*r.S&&r.P===7*(r.S-7)),ordered:rows.every(r=>r.S<r.M&&r.M<r.P),overlap:JSON.stringify(overlaps)==='[{"a":"S","b":"M","values":[]},{"a":"S","b":"P","values":[]},{"a":"M","b":"P","values":[28]}]',scale:stages.every(z=>z.addCommutes)&&stages.filter(z=>z.productCommutes).length===1,inverseNegative:inverse.addressMatches.join(",")==="4,10"&&inverse.weightMatches.join(",")==="1,4,7,10"};
 if(!Object.values(tests).every(Boolean))throw Error(JSON.stringify({tests,inverse}));return {rows,groups,sets,overlaps,stages,inverse,tests};
}
console.log(JSON.stringify(experiment(),null,2));
