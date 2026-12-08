// GZ907; actual V8 execution, Node CLI not run in this session.
function run(){
const branches=[..."子丑寅卯辰巳午未申酉戌亥"], stems=[..."甲乙丙丁戊己庚辛壬癸"];
const core=[..."水土木木土火火土金金土水"], se=[..."木木火火土土金金水水"], kills={木:"金",火:"水",土:"木",金:"火",水:"土"};
// 1939 NLC scan PDF pages 23–24, printed pages 13–14, manually transcribed, not OCR.
const g=[..."申酉子亥寅卯午巳戌未"], bg=[..."辰卯申酉寅亥子卯午巳寅未"];
const cand=(e,i)=>branches.filter((b,k)=>core[k]===kills[e]&&k%2===i%2);
const st=stems.map((s,i)=>({s,observed:g[i],candidates:cand(se[i],i)}));
const br=branches.map((b,i)=>({b,observed:bg[i],candidates:cand(core[i],i),viaStem:g[se.findIndex((e,k)=>e===core[i]&&k%2===i%2)]}));
const anchorA=[7,4],anchorB=[8,4]; const mod=x=>(x%12+12)%12;let fits=[];for(let a of [1,5,7,11])for(let t=0;t<12;t++)if(anchorA.every((v,i)=>mod(a*v+t)===anchorB[i]))fits.push([a,t]);
// Conventional hidden-stem element incidence is a diagnostic comparison target, not a transcribed Song table.
const hidden=["水","土金水","木火土","木","土木水","火金土","火土","土火木","金水土","金","土金火","水木"];
const starts={木:11,火:2,土:8,金:5,水:8};let ten=Object.entries(starts).flatMap(([e,b])=>[[b,e,"生"],[mod(b+8),e,"墓"]]);
const pairs=(arr)=>new Set(arr.map(([i,e])=>i+":"+e));
const h=pairs(hidden.flatMap((s,i)=>[...s].map(e=>[i,e]))), base=core.map((e,i)=>[i,e]);
const missing=(a)=>[...h].filter(x=>!a.has(x)).map(x=>{let [i,e]=x.split(":");return branches[+i]+e});
const stages=[...base,...ten], remainder=[[4,"木"],[7,"火"],[10,"金"],[1,"水"]];
let results={scope:"Conditional element-level comparison; not proof of an original complete hidden-stem table, dates or divination.",st,br,anchorA,anchorB,affineFits:fits,ten:ten.map(([i,e,r])=>[branches[i],e,r]),projection:{tenCount:ten.length,tenSubset:ten.every(([i,e])=>h.has(i+":"+e)),standardHidden:h.size,coreAndTen:pairs(stages).size,missing:missing(pairs(stages)),coreTenRemainder:pairs([...stages,...remainder]).size,missingWithRemainder:missing(pairs([...stages,...remainder])),missingWithSiEarth:missing(pairs([...stages,...remainder,[5,"土"]]))},assertions:[]};
for(let [name,test] of Object.entries({allStemControlParity:st.every(x=>x.candidates.includes(x.observed)),stemUnique:st.filter(x=>x.candidates.length===1).length===8,allBranchControlParity:br.every(x=>x.candidates.includes(x.observed)),branchUnique:br.filter(x=>x.candidates.length===1).length===10,stemProjectionOneMismatch:br.filter(x=>x.observed!==x.viaStem).map(x=>x.b).join("")==="子",noAffine:fits.length===0,tenSubset:results.projection.tenSubset,tenCount:ten.length===10,hiddenNotRecovered:results.projection.missingWithSiEarth.length===2})){if(!test)throw Error(name);results.assertions.push(name)}
return results;
}
console.log(JSON.stringify(run(),null,2));
