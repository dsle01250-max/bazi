// GZ785 frozen GZ784 A
function run(A){
 const checks=[],ck=(k,v)=>{if(!v)throw Error(k);checks.push(k)},res=n=>1+(n-1)%9;
 // Liu 2007 printed paragraphs first three ages, not the erroneous consolidated table.
 const clauses=[["日",[5,14,23]],["月",[8,17,26]],["木",[9,18,27]],["火",[6,15,24]],["水",[3,12,21]],["金",[4,13,22]],["土",[2,11,20]],["罗睺",[1,10,19]],["计都",[7,16,25]]].map(([star,ages])=>({star,ages,residue:res(ages[0])}));
 const table=[["罗睺",1],["土",2],["水",3],["金",4],["日",5],["月",7],["计都",8],["木",9]].map(([star,n])=>({star,n}));
 ck("all three quoted first ages per paragraph match one residue",clauses.every(x=>x.ages.every(n=>res(n)===x.residue)));
 const map=Array.from({length:9},(_,i)=>clauses.find(x=>x.residue===i+1)?.star);
 ck("all nine clauses match frozen Tang sequence",map.join()===A.join());
 const invalid=table.filter(x=>map[x.n-1]!==x.star),missing=Array.from({length:9},(_,i)=>i+1).filter(n=>!table.some(x=>x.n===n));
 ck("printed table 2 mislabeled, missing fire",invalid.map(x=>x.star).join()==="月,计都"&&missing.join()==="6");
 const coverage=Array.from({length:108},(_,i)=>({age:i+1,paragraph:map[res(i+1)-1],summary:table.find(x=>x.n===res(i+1))?.star??null}));
 const counts={correct:coverage.filter(x=>x.paragraph===x.summary).length,wrong:coverage.filter(x=>x.summary&&x.paragraph!==x.summary).length,missing:coverage.filter(x=>!x.summary).length};
 ck("12 repeats magnify three affected residue classes",counts.correct===72&&counts.wrong===24&&counts.missing===12);
 const layout=clauses.map(x=>x.residue), inversions=layout.reduce((n,x,i)=>n+layout.slice(i+1).filter(y=>y<x).length,0);
 ck("paragraph layout not chronological",layout.join()!=="1,2,3,4,5,6,7,8,9");
 const heavens=[{name:"赤虚",ages:[1,10,19]},{name:"游盛",ages:[2,11,20]},{name:"飞柱",ages:[3,12,21]}].map(x=>({...x,residue:res(x.ages[0]),associatedStar:map[res(x.ages[0])-1]}));
 ck("three heaven paragraphs agree on residue within each",heavens.every(x=>x.ages.every(n=>res(n)===x.residue)));
 const countPerm=n=>Array.from({length:n},(_,i)=>i+1).reduce((x,y)=>x*y,1);
 ck("three known labels leave six factorial unconstrained bijections",countPerm(6)===720);
 const p3838=[{star:"月",age:8},{star:"木",age:9}];
 ck("catalogue two surviving age anchors both match",p3838.every(x=>map[res(x.age)-1]===x.star));
 return {scope:"P3779 via Liu 2007 corrected paragraphs, not manuscript photo. 108 rows conditional periodic reconstruction; not 108 independently attested cases. Three heavens distinct subsystem; equal residue links age not semantic identity. P3838 from BnF catalogue; remaining seven unknown. 882 printed calendar title only, no gender order.",checks,clauses,map,table,invalid,missing,counts,coverage,layout,inversions,heavens,p3838,remainingHeavenBijections:countPerm(6),remainingP3838Bijections:countPerm(7)};
}
console.log(JSON.stringify(run(["罗睺","土","水","金","日","火","计都","月","木"]),null,2));
