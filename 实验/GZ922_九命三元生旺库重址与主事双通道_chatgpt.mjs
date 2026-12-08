import fs from 'node:fs';
// Usage: node <script> <GZ614 output> <GZ921 output>
function run(n,old){
 const E="木火土金水",G="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",core="水土木木土火火土金金土水",A={木:11,火:2,土:8,金:5,水:8},mod=(x,n)=>(x%n+n)%n;
 const P=n.sex.map(x=>x.pillar),N=new Map(n.sex.map(x=>[x.pillar,x.element]));
 const elem=p=>[E[Math.floor(G.indexOf(p[0])/2)],core[B.indexOf(p[1])],N.get(p)];
 const tri=e=>[0,4,8].map(d=>B[mod(A[e]+d,12)]);
 const count=a=>a.reduce((m,x)=>(m[x]=(m[x]||0)+1,m),{});
 const rows=P.map(p=>{let es=elem(p),ts=es.map(tri),u=[...new Set(ts.flat())],t=ts.map(x=>x.join(""));return {p,es,ts,distinct:u.length,elementCount:new Set(es).size,triadCount:new Set(t).size,soilWaterCollapse:new Set(es).size!==new Set(t).size,key:t.join("|"),selfMembership:ts.map(x=>x.includes(p[1]))}});
 const bins=count(rows.map(x=>x.distinct)),elementBins=count(rows.map(x=>x.elementCount)),groups={};for(let x of rows)(groups[x.key]??=[]).push(x.p);
 const memberBins=count(rows.map(x=>x.selfMembership.filter(Boolean).length)),collapse=rows.filter(x=>x.soilWaterCollapse).map(x=>x.p);
 const v0=old.cases.find(x=>x.name==="庚子本气").p;
 const variants=["丙戌","丙午"].map(month=>{let p={...v0,月:month},f=P[mod(P.indexOf(month)-9,60)],year=P.indexOf(p.年),j=mod(B.indexOf(month[1])-2,12),expected=P[mod(12*(year%5)+2+j,60)];return {month,explicitFetal:p.胎,predictedFetal:f,fetalMatch:f===p.胎,expectedMonth:expected,monthDunMatch:expected===month,soilBranches:["胎","月","日","时"].filter(k=>core[B.indexOf(p[k][1])]==="土").length,monthNayin:N.get(month),yearNayin:N.get(p.年),monthControlsYear:mod(E.indexOf(N.get(p.年))-E.indexOf(N.get(month)),5)===2}});
 const examples=[{id:"土制水",source:["丙辰","丁巳"],target:["丙子","癸亥"]},{id:"火制金",source:["戊子","己丑","丙寅","丁卯"],target:["壬申","癸酉"]}];
 const phase=(e,b)=>mod(B.indexOf(b)-A[e],12), phaseLabels=["生","沐浴","冠带","临官","旺","衰","病","死","墓","绝","胎","养"];
 const pairs=examples.flatMap(x=>x.source.flatMap(s=>x.target.map(t=>{let se=N.get(s),te=N.get(t);return {id:x.id,s,t,se,te,control:mod(E.indexOf(te)-E.indexOf(se),5)===2,own:[phaseLabels[phase(se,s[1])],phaseLabels[phase(te,t[1])]],cross:[phaseLabels[phase(se,t[1])],phaseLabels[phase(te,s[1])]]}})));
 const weight={胎:{domain:10,affairs:2},月:{domain:10,affairs:6},日:{domain:10,affairs:8},时:{domain:10,affairs:10}};
 const assertions=[];function check(k,v){if(!v)throw Error(k);assertions.push(k)}
 check("frozen60",rows.length===60);check("triadDistinctMultiple3",rows.every(x=>[3,6,9].includes(x.distinct)&&x.distinct===3*x.triadCount));check("soilWaterOnly",rows.every(x=>x.soilWaterCollapse===(x.es.includes("土")&&x.es.includes("水"))));check("nineNotAlwaysDistinct",rows.some(x=>x.distinct<9)&&rows.some(x=>x.distinct===9));check("groupConservation",Object.values(groups).flat().length===60);check("loss",Object.keys(groups).length<60);check("variantF",variants[0].fetalMatch&&!variants[1].fetalMatch);check("variantDunDiscriminates",variants[0].monthDunMatch&&!variants[1].monthDunMatch);check("soilBranchDifference",variants[0].soilBranches===4&&variants[1].soilBranches===3);check("pairsControl",pairs.every(x=>x.control));check("fireNotUniformWang",pairs.filter(x=>x.id==="火制金").some(x=>!["旺","临官","生"].includes(x.own[0])));check("weightChannels",Object.values(weight).reduce((s,x)=>s+x.domain,0)===40&&Object.values(weight).reduce((s,x)=>s+x.affairs,0)===26);
 return {scope:"Formal conditional stem/branch/nayin element triads using the older forward water-earth shared anchor, not a reconstructed historical nine-life algorithm or fortune score. Printed month variants retained. Textual class examples Cartesian-expanded, not independent observations. Weight channels transcribed, no aggregation rule claimed.",rows,bins,elementBins,groups,groupCount:Object.keys(groups).length,collapse,memberBins,variants,pairs,weight,assertions};
}
console.log(JSON.stringify(run(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
