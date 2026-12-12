// IR121: source-defined lookup and 9-palace movement; not astrological efficacy.
const B='子丑寅卯辰巳午未申酉戌亥', S='甲乙丙丁戊己庚辛壬癸';
const mod=(x,n)=>(x%n+n)%n, gz=q=>S[mod(q,10)]+B[mod(q,12)];
const q=x=>Array.from({length:60},(_,i)=>i).find(i=>gz(i)===x);
const palace=n=>mod(n-1,9)+1;
const names=' 坎坤震巽中乾兑艮离';
const lu='寅卯巳午巳午申酉亥子', yang='未申酉亥丑子丑寅卯巳', yin='丑子亥酉未申未午巳卯';
const horse=b=>B[mod(2-3*mod(b,4),12)];
const address=(owner,role)=>{
 const y=q(owner),b=role==='禄'?lu[y%10]:role==='马'?horse(y%12):role==='阳贵'?yang[y%10]:yin[y%10];
 // Five Tiger: year 甲/己 starts 丙寅. Continue through 子丑 rather than resetting at 子.
 const start=2+2*(y%5),k=mod(B.indexOf(b)-2,12);
 return Array.from({length:60},(_,i)=>i).find(i=>i%10===mod(start+k,10)&&i%12===B.indexOf(b));
};
const input=[
 ['選擇紀要下','年','甲子','丁卯','阳贵','辛未',9],
 ['選擇紀要下','年','甲子','丁卯','禄','丙寅',1],
 ['選擇紀要下','命','丁卯','甲子','马','乙巳',1],
 ['選擇紀要下','命','丁卯','甲子','阴贵','己酉',5],
 ['協紀8','年','甲子','丙寅','禄','丙寅',5],
 ['協紀8','年','甲子','丁卯','禄','丙寅',1],
 ['協紀8','年','乙丑','己卯','禄','己卯',5],
 ['協紀8','年','乙丑','己卯','马','丁亥',4],
 ['協紀8','年','乙丑','庚辰','禄','己卯',1],
 ['協紀8','年','乙丑','庚辰','马','丁亥',3],
 ['協紀8夏','年','乙丑','癸未','阳贵','甲申',6],
 ['協紀8夏','年','乙丑','癸未','阴贵','戊子',1],
 ['協紀33','命','甲子','乙丑','禄','丙寅',6],
 ['協紀33','命','甲子','乙丑','阳贵','辛未',2],
 ['協紀33','命','甲子','乙丑','阴贵','丁丑',8]
];
const rows=input.map(([source,ownerRole,owner,anchor,role,target,observed])=>{
 const a=q(anchor),t=address(owner,role),d=mod(t-a,60),b=mod(t-a,12);
 return {source,ownerRole,owner,anchor,role,target,generatedTarget:gz(t),observed,observedPalace:names[observed],d60:d,d12:b,forward:palace(5+d),branchOnly:palace(5+b),signed:palace(5+t-a),seasonalPalace:palace(5+(source==='協紀8夏'?-d:d)),backwardLabels:palace(5+mod(a-t,60)),bothReverse:palace(5-mod(a-t,60))};
});
const branchSource=[
 ['甲子','丙寅','禄',5],['甲子','丁卯','禄',7],
 ['乙丑','己卯','禄',5],['乙丑','己卯','马',4],
 ['乙丑','庚辰','禄',7],['乙丑','庚辰','马',3]
].map(([owner,anchor,role,observed])=>({owner,anchor,role,observed,branchOnly:palace(5+mod(address(owner,role)-q(anchor),12)),full:palace(5+mod(address(owner,role)-q(anchor),60))}));
const dedup=rows.filter((r,i)=>rows.findIndex(t=>[t.ownerRole,t.owner,t.anchor,t.role,t.observed].join('|')===[r.ownerRole,r.owner,r.anchor,r.role,r.observed].join('|'))===i);
const scores={};
for(const k of ['forward','branchOnly','signed','seasonalPalace'])scores[k]={all:dedup.filter(r=>r[k]===r.observed).length,n:dedup.length,selection:rows.filter(r=>r.source==='選擇紀要下'&&r[k]===r.observed).length,volume33:rows.filter(r=>r.source==='協紀33'&&r[k]===r.observed).length,summer:rows.filter(r=>r.source==='協紀8夏'&&r[k]===r.observed).length};
const grid=[];
for(let a=0;a<60;a++)for(let t=0;t<60;t++){
 const d=mod(t-a,60),f=palace(5+d),r=palace(5-d),br=palace(5+mod(t-a,12)),bl=palace(5+mod(a-t,60));
 grid.push({f,r,br,bl,d,lap:[0,1,2].map(k=>palace(5+d+60*k))});
}
const abstract={pairs:grid.length,branchEqualsFull:grid.filter(x=>x.f===x.br).length,forwardEqualsReverse:grid.filter(x=>x.f===x.r).length,reversePalaceEqualsReverseLabel:grid.filter(x=>x.r===x.bl).length,threeLapsDistinct:grid.filter(x=>new Set(x.lap).size===3).length,jointPeriod:180};
const solstice=['禄','马','阳贵','阴贵'].map(role=>{
 const owner='甲子',anchor='庚午',t=address(owner,role),a=q(anchor),d=mod(t-a,60);
 return {role,target:gz(t),anchor,d60:d,before:palace(5+d),afterReversePalace:palace(5-d),afterReverseLabels:palace(5+mod(a-t,60)),afterBothReverse:palace(5-mod(a-t,60)),fixedDirection:palace(5+d)};
});
const out={scope:'text rule reconstruction; summer reversal is an unverified conditional implementation, not an observed summer case in Xuanze Jiyao',rows,dedupCount:dedup.length,scores,targetMatches:rows.filter(r=>r.generatedTarget===r.target).length,branchSource,branchMatches:branchSource.filter(r=>r.branchOnly===r.observed).length,branchFullMatches:branchSource.filter(r=>r.full===r.observed).length,abstract,solstice:{scope:'synthetic solar longitude 90−epsilon/90+epsilon with fixed 甲子 year/庚午 solar month, not historical dating',rows:solstice}};
if(out.targetMatches!==15||scores.forward.all!==dedup.length||out.branchMatches!==6||abstract.branchEqualsFull!==1440||abstract.forwardEqualsReverse!==420||abstract.reversePalaceEqualsReverseLabel!==60||abstract.threeLapsDistinct!==3600)throw Error('regression');
console.log(JSON.stringify(out,null,2));
