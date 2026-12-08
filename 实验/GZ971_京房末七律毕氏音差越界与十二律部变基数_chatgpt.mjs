// GZ971 independent exact-threshold delta; run from repo root.
import fs from 'node:fs';
const calc = function(jf){
const checks=[],check=(n,b)=>{if(!b)throw Error(n);checks.push(n)},mod=(n,m)=>(n%m+m)%m;
const gcd=(a,b)=>b?gcd(b,a%b):a, f=(n,d)=>{n=BigInt(n);d=BigInt(d);let g=gcd(n,d);return [n/g,d/g]},mul=(a,b)=>f(a[0]*b[0],a[1]*b[1]),div=(a,b)=>f(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>a[0]*b[1]>b[0]*a[1]?1:a[0]*b[1]<b[0]*a[1]?-1:0,pow=(a,n)=>f(a[0]**BigInt(n),a[1]**BigInt(n)),str=a=>a.join("/"),cents=a=>1200*Math.log2(Number(a[0])/Number(a[1]));
const base=jf.chain.filter(x=>x.g<12).sort((a,b)=>a.m-b.m),L=x=>f(x.num,x.den),C=f(531441,524288),half=f(1,2);
const gaps=base.map((x,b)=>{let next=b===11?half:L(base[b+1]);return div(L(x),next)});
const rows=jf.chain.map(x=>{let b=mod(7*x.g,12),q=Math.floor(x.g/12),raw=div(L(base[b]),pow(C,q)),normalized=cmp(raw,half)<0?mul(raw,f(2,1)):raw,over=cmp(pow(C,q),gaps[b])>0;let actualInterval=base.findLastIndex(a=>cmp(L(a),L(x))>=0);return {g:x.g,name:x.name,ideal:b,q,gap:str(gaps[b]),accumulated:str(pow(C,q)),cross:over,computed:mod(b+Number(over),12),actual:x.m,interval:actualInterval,rank:x.i,fixedFive:Math.floor(x.i/5),days:x.days,start:x.start,lengthMatch:cmp(normalized,L(x))===0}});
const summaries=base.map((x,b)=>{let actual=rows.filter(y=>y.actual===b),ideal=rows.filter(y=>y.ideal===b),fixed=rows.filter(y=>y.fixedFive===b);return {b,name:x.name,gap:str(gaps[b]),gapCents:cents(gaps[b]),rank:x.i,day:x.start,actualCount:actual.length,actualDays:actual.reduce((a,y)=>a+y.days,0),idealCount:ideal.length,idealDays:ideal.reduce((a,y)=>a+y.days,0),fixedDays:fixed.reduce((a,y)=>a+y.days,0)}});
check("frozen 60 rows and 12 anchors",rows.length===60&&base.length===12);
check("exact comma-power identity on 60 pitches",rows.every(x=>x.lengthMatch));
check("only two exact gap sizes",new Set(gaps.map(str)).size===2);
check("seven small gaps and five large gaps",gaps.filter(x=>str(x)==="256/243").length===7&&gaps.filter(x=>str(x)==="2187/2048").length===5);
check("3 commas below limma, 4 commas above limma below apotome",cmp(pow(C,3),f(256,243))<0&&cmp(pow(C,4),f(256,243))>0&&cmp(pow(C,4),f(2187,2048))<0);
check("exact threshold predicts seven crossings g53..59",rows.filter(x=>x.cross).map(x=>x.g).sort((a,b)=>a-b).join(",")==="53,54,55,56,57,58,59");
check("threshold matches actual block 60/60",rows.every(x=>x.computed===x.actual));
check("independent direct anchor comparison matches 60/60",rows.every(x=>x.interval===x.actual));
check("fixed five count is rival 55/60",rows.filter(x=>x.fixedFive===x.actual).length===55);
check("variable counts 6/4/6/4/6/4/5/6/4/6/4/5",summaries.map(x=>x.actualCount).join(",")==="6,4,6,4,6,4,5,6,4,6,4,5");
check("actual days 30 or 31 and 366 sum",summaries.every(x=>[30,31].includes(x.actualDays))&&summaries.reduce((a,x)=>a+x.actualDays,0)===366);
check("seven crossing pitches are not seven one-day pitches",rows.filter(x=>x.cross).every(x=>x.days!==1));
return {round:"GZ971",scope:"Exact rational diagnosis of GZ743 frozen ideal pitches and manually transcribed row order/day counts. Anchor interval prediction is mathematical; GZ742 grouping from successive named standard pipes, not independent ancient month labels. No measured sound or calendar date.",checks,summary:{commaCents:cents(C),threeCommaCents:cents(pow(C,3)),fourCommaCents:cents(pow(C,4)),smallGapCents:cents(f(256,243)),largeGapCents:cents(f(2187,2048)),thresholdMatches:60,fixedFiveMatches:55,crossings:rows.filter(x=>x.cross).length},summaries,rows};
};
console.log(JSON.stringify(calc(JSON.parse(fs.readFileSync('原始证据/GZ743_五子日音双模型与京房六十律相生驻留双序实际输出_chatgpt.json','utf8'))),null,2));
