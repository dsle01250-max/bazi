// GZ435. 子=0, 甲子=0. Inclusive numeric count, distinct triad and cardinal maps, synthetic typed domain.
function run(){
 const mod=(x,n=12)=>(x%n+n)%n,R=n=>Array.from({length:n},(_,i)=>i),B="子丑寅卯辰巳午未申酉戌亥",S="甲乙丙丁戊己庚辛壬癸",name=j=>S[j%10]+B[j%12];
 const gold=[5,1,9],sourceGold=[5,1,9,5,1,9,5,1,9,5,1,9],sourceAnnual=[7,4,1,10,7,4,1,10,7,4,1,10];
 const num=R(3).map(r=>{const bs=R(12).filter(b=>b%3===r),weights=bs.map(b=>9-b%6),sum=weights.reduce((a,b)=>a+b,0);return {r,bs,weights,sum,inclusive:mod(sum-1),zeroBased:mod(sum),expected:gold[r]}});
 const rows=R(12).map(b=>({b,g:mod(5-4*b),a:mod(7-3*b),triple:[-2,-1,0].map(d=>mod(7-3*b+d)),cang:mod(9-3*b),gOK:mod(5-4*b)===sourceGold[b],aOK:mod(7-3*b)===sourceAnnual[b]}));
 const hour=(d,h)=>R(60).find(j=>j%12===h&&j%10===mod(2*(d%5)+h,10));
 const joint={total:0,branchGold:0,fixed:0,both:0,branchOnly:0,fixedOnly:0,goldTriad:0};
 for(let d=0;d<60;d++)for(let h=0;h<12;h++){let f=[1,5,9].includes(hour(d,h)),g=h===rows[d%12].g;joint.total++;joint.branchGold+=+g;joint.fixed+=+f;joint.both+=+(f&&g);joint.branchOnly+=+(g&&!f);joint.fixedOnly+=+(f&&!g);joint.goldTriad+=+[1,5,9].includes(h)}
 const mp=(y,m)=>R(60).find(j=>j%12===mod(m+1)&&j%10===mod(2*(y%5)+m+1,10));
 const gRows=R(60).flatMap(y=>{let a=y%2===0?1:7;return [4,10].map(x=>{let b=mod(y%12+x-a),m=mod(b-2)+1,p=mp(y,m),forward=b===mod(y%12+3),male=forward===(y%2===0)?"绞":"勾";return {y,b,m,p,kuigang:x===4?"罡":"魁",male,female:male==="绞"?"勾":"绞",same:Math.floor(y/10)===Math.floor(p/10),unordered:[mod(y%12-3),mod(y%12+3)].includes(b)}})});
 const out={num,rows,jointKeys:new Set(rows.map(x=>`${x.g},${x.a}`)).size,goldMatches:rows.filter(x=>x.gOK).length,annualMatches:rows.filter(x=>x.aOK).length,goldEqualsAnnual:rows.filter(x=>x.g===x.a).map(x=>B[x.b]),goldInTriple:rows.filter(x=>x.triple.includes(x.g)).map(x=>B[x.b]),joint,goujiao:{coarse:gRows.length,unordered:gRows.filter(x=>x.unordered).length,maleLabel:gRows.filter(x=>(x.kuigang==="罡")===(x.male==="绞")).length,femaleLabel:gRows.filter(x=>(x.kuigang==="罡")===(x.female==="绞")).length,same:gRows.filter(x=>x.same).length,examples:gRows.filter(x=>x.y<2).map(x=>({...x,year:name(x.y),month:name(x.p)})),all:gRows},limits:"day-branch vs day-hour is synthetic normalized comparison; not historical input identity"};
 if(out.goldMatches!==12||out.annualMatches!==12||out.jointKeys!==12||joint.both!==12||out.goujiao.same!==21||out.goujiao.maleLabel!==120||out.goujiao.femaleLabel!==0||!num.every(x=>x.inclusive===x.expected&&x.zeroBased!==x.expected))throw Error("regression");
 return out;
}
console.log(JSON.stringify(run(),null,2));
