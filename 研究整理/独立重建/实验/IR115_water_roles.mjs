// IR115: NA06403 vol.1 ll.315-319; vol.2 ll.1005-1008,1072.
// Reuse IR114's exact static labels; do not infer missing historical conditions.
const mountains=[...'子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬'];
const stat={木:'卯巽寅甲乙',火:'巳丙丁午',土:'丑艮未坤辰戌',金:'庚酉辛申乾',水:'亥壬子癸'};
const yin='亥卯巽丑艮未巳丙丁庚酉辛',yang='壬子癸寅甲乙坤辰戌午申乾';
const E=m=>Object.keys(stat).find(k=>stat[k].includes(m)),P=m=>yin.includes(m)?'阴':yang.includes(m)?'阳':null;
const mod=(x,m)=>(x%m+m)%m;
const soil=[];
for(let i=0;i<24;i++)if(E(mountains[i])==='土'&&E(mountains[mod(i-1,24)])!=='土'){
 let n=1;while(E(mountains[mod(i+n,24)])==='土')n++;
 const before=E(mountains[mod(i-1,24)]),after=E(mountains[mod(i+n,24)]);
 soil.push({mountains:Array.from({length:n},(_,j)=>mountains[mod(i+j,24)]).join(''),before,after,slots:n,transition:before!==after});
}
const direct=mountains.flatMap((m,i)=>{const a=E(m),b=E(mountains[(i+1)%24]);return a!==b&&a!=='土'&&b!=='土'?[{from:m,to:mountains[(i+1)%24],a,b}]:[]});
// "前段" rather than silently restore missing left-turn heading; source explicitly names next section right-turn.
// Coarse outcome labels: 吉/中/凶; source wording and grade preserved as transcription tags.
const groups=[
 ['前段','官旺','艮卯','吉','凶'],
 ['前段','官旺','寅甲','中平','凶'],
 ['前段','衰','乙辰','凶','吉'],
 ['前段','其他','壬子巽巳丙午丁未坤申','凶','吉'],
 ['前段','胎','庚酉','凶','凶'],
 ['右旋','养生','丙','大吉','凶'],
 ['右旋','养生','未','颇吉','凶'],
 ['右旋','养生','午','中平','凶'],
 ['右旋','冠带','乙辰','凶','凶']
];
const coarse=x=>x.includes('吉')?'吉':x.includes('中')?'中':'凶';
const observations=groups.flatMap(([section,stage,ms,arrive,leave])=>[...ms].flatMap(m=>[['来',arrive],['去',leave]].map(([flow,word])=>({section,stage,mountain:m,element:E(m),polarity:P(m),flow,word,outcome:coarse(word)}))));
function bound(fields){
 const groups={};for(const r of observations){const k=fields.map(f=>r[f]).join('|');(groups[k]??=[]).push(r);}
 let max=0;const conflicting=[];
 for(const [k,v] of Object.entries(groups)){const freq={};for(const r of v)freq[r.outcome]=(freq[r.outcome]||0)+1;max+=Math.max(...Object.values(freq));if(Object.keys(freq).length>1)conflicting.push({k,freq,rows:v.map(r=>r.section+r.mountain+r.flow+r.outcome)});}
 return {fields,keys:Object.keys(groups).length,max,conflicting};
}
const pairs=groups.flatMap(([section,stage,ms,a,b])=>[...ms].map(m=>({section,stage,mountain:m,arrive:coarse(a),leave:coarse(b),different:coarse(a)!==coarse(b)})));
const cross=pairs.filter(r=>r.section==='右旋').map(r=>{const q=pairs.find(s=>s.section==='前段'&&s.mountain===r.mountain);return {mountain:r.mountain,previous:[q.arrive,q.leave],right:[r.arrive,r.leave],changed:[q.arrive!==r.arrive,q.leave!==r.leave]};});
const out={scope:'conditional electronic text transcription; information bounds not prediction accuracy or observed efficacy',soil,direct,pairs,observations,bounds:[['element'],['element','polarity'],['mountain'],['mountain','section'],['mountain','flow'],['element','polarity','section','flow'],['mountain','section','flow'],['stage','polarity','section','flow']].map(bound),flowPairs:pairs.length,flowDifferences:pairs.filter(r=>r.different).length,cross,commonSectionOutputs:cross.length*2,sectionDifferences:cross.reduce((t,r)=>t+r.changed.filter(Boolean).length,0)};
if(soil.length!==4||soil.filter(x=>x.transition).length!==2||observations.length!==46||new Set(yin+yang).size!==24||out.flowDifferences!==19||out.sectionDifferences!==8)throw Error('regression');
console.log(JSON.stringify(out,null,2));
