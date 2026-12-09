// Frozen P374 source blob 6d0f08ac8c1fb979441f6185ba370ad7bc9aa02c
const rows={"子":["危11","危10","危9","危8","危7","危6","危5","危4","危3","危2","危1","虚9","虚8","虚7","虚6","虚5","虚4","虚3","虚2","虚1","女11","女10","女9","女8","女7","女6","女5","女4","女3","女2"],"丑":["女1","女0","牛6","牛5","牛4","牛3","牛2","牛1","牛0","斗23","斗22","斗21","斗20","斗19","斗18","斗17","斗16","斗15","斗14","斗13","斗12","斗11","斗10","斗9","斗8","斗7","斗6","斗5","斗4","斗3"],"巳":["轸9","轸8","轸7","轸6","轸5","轸4","轸3","轸2","轸1","翼19","翼18","翼17","翼16","翼15","翼14","翼13","翼12","翼11","翼10","翼9","翼8","翼7","翼6","翼5","翼4","翼3","翼2","翼1","张16","张15"],"午":["张14","张13","张12","张11","张10","张9","张8","张7","张6","张5","张4","张3","张2","张1","星6","星5","星4","星3","星2","星1","柳13","柳12","柳11","柳10","柳9","柳8","柳7","柳6","柳5","柳4"]};
function experiment(rows){
 const mod=(x,n=12)=>(x%n+n)%n,checks=[],check=(n,v)=>{if(!v)throw Error(n);checks.push(n)};
 const names="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸",D="木金土日月火水",branches="子丑寅卯辰巳午未申酉戌亥";
 const cells=Object.entries(rows).flatMap(([p,row])=>row.map((label,c)=>({p:branches.indexOf(p),c:c+1,label,s:label[0],d:+label.slice(1),jing:D[names.indexOf(label[0])%7]})));
 check("P374四宫120格",cells.length===120&&new Set(cells.map(x=>x.label)).size===120&&Object.values(rows).every(a=>a.length===30));
 const freq={},signatures={},counts={jing:0,luo:0,chuan:0,guard:0,guardStrict:0,opposition:0,oppositionLuo:0,trine:0,sameDegreeNumber:0,luoDifferentNumber:0,sameNumberDifferentLuo:0,jingLuo:0,jingCrossPalace:0,guardDifferentJing:0};
 const examples={};
 for(const a of cells)for(const z of cells){const p=mod(z.p-a.p),j=a.jing===z.jing,l=a.c===z.c,s=a.label===z.label,g=p===0,o=p===6,t=p===4||p===8,strict=g&&j,n=a.d===z.d;
  const v={jing:j,luo:l,chuan:s,guard:g,guardStrict:strict,opposition:o,oppositionLuo:o&&l,trine:t,sameDegreeNumber:n,luoDifferentNumber:l&&!n,sameNumberDifferentLuo:n&&!l,jingLuo:j&&l,jingCrossPalace:j&&!g,guardDifferentJing:g&&!j};
  for(const [k,x] of Object.entries(v))if(x){counts[k]++;if(!examples[k])examples[k]=[a,z];}
  const key=[j,l,s,g,o,t].map(Number).join("");signatures[key]=(signatures[key]||0)+1;
  if(s&&!(j&&l&&g))throw Error("identity implication");if(g&&o||g&&t||o&&t)throw Error("coarse exclusive");
 }
 for(const x of cells)freq[x.jing]=(freq[x.jing]||0)+1;
 check("同列四原像",counts.luo===30*16);
 check("串候选严格同址",counts.chuan===120);
 check("守宽3600",counts.guard===3600);
 check("守窄严格小于宽",counts.guardStrict<counts.guard);
 check("经络均非互相蕴含",counts.jingLuo<counts.jing&&counts.jingLuo<counts.luo);
 check("数字度非列",counts.luoDifferentNumber>0&&counts.sameNumberDifferentLuo>0);
 check("对宫与对列不等价",counts.oppositionLuo<counts.opposition&&counts.oppositionLuo>0);
 check("钓与经络允许重叠",Object.keys(signatures).some(k=>k[5]==="1"&&(k[0]==="1"||k[1]==="1")));
 const fillDist={};for(let a=0;a<12;a++)for(let b=0;b<12;b++)for(let c=0;c<12;c++)for(let d=0;d<12;d++){let k=new Set([a,b,c,d]).size;fillDist[k]=(fillDist[k]||0)+1;}
 check("填四实位可重复",Object.values(fillDist).reduce((a,b)=>a+b,0)===20736&&fillDist[1]===12);
 return {scope:"P374 frozen 4 palace 120 integer labels, secondary transcription. Ordered pairs incl self. Jing = fixed mansion ruler, luo = same ordinal column not physical angle, chuan = exact discrete address (main text candidate), guardStrict = same palace and same jing sensitivity only, oppositionLuo = opposition AND same column, trine = branch offset ±4. No full original chart; fill distribution is symbolic branch inputs, not valid natal pillars.",rows,cells,freq,total:cells.length**2,counts,signatures,examples,fillDist,checks};
}
console.log(JSON.stringify(experiment(rows),null,2));
