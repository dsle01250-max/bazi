// GZ973 independent conditional delta from frozen GZ353/GZ743.
import fs from 'node:fs';
const calc = function(old,jf){
const checks=[],check=(n,v)=>{if(!v)throw Error(n);checks.push(n)},gcd=(a,b)=>b?gcd(b,a%b):a,f=(n,d)=>{n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}let g=gcd(n<0n?-n:n,d);return [n/g,d/g]},mul=(a,b)=>f(a[0]*b[0],a[1]*b[1]),div=(a,b)=>f(a[0]*b[1],a[1]*b[0]),sub=(a,b)=>f(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),cmp=(a,b)=>a[0]*b[1]>b[0]*a[1]?1:a[0]*b[1]<b[0]*a[1]?-1:0,pow=(a,k)=>f(a[0]**BigInt(k),a[1]**BigInt(k)),str=a=>a.join("/"),cents=a=>1200*Math.log2(Number(a[0])/Number(a[1])),one=f(1,1),half=f(1,2),C=f(531441,524288);
const raw=old.rows.slice(0,13),base=raw[0].old36,exact=raw.map(x=>f(x.variant36,base)),D=f(7153,base);
const edges=raw.slice(0,12).map((x,i)=>{const a=f(x.old36,base),b=f(raw[i+1].old36,base),m=div(b,a),h=div(exact[i+1],exact[i]),error=sub(exact[i+1],mul(m,exact[i])),pred=mul(D,sub(f(i+1,1),mul(m,f(i,1))));return {i,from:x.name,to:raw[i+1].name,oldMultiplier:str(m),newMultiplier:str(h),newMultiplierCents:cents(h),additiveCorrection:str(error),correctionMatches:cmp(error,pred)===0};});
const byB=raw.slice(0,12).sort((a,b)=>a.rank-b.rank),anchors=byB.map(x=>f(x.variant36,base)),liu=byB.map(x=>f(63-3*x.rank,63));
const runs=[60,360].map(n=>{const rows=Array.from({length:n},(_,g)=>{let b=(7*g)%12,q=Math.floor(g/12),v=div(anchors[b],pow(C,q));while(cmp(v,half)<0)v=mul(v,f(2,1));const part=anchors.findLastIndex(a=>cmp(a,v)>=0);return {g,b,q,part,length:str(v)};});return {n,resetUnique:new Set(rows.map(x=>str(anchors[x.b]))).size,retainedUnique:new Set(rows.map(x=>x.length)).size,counts:Array.from({length:12},(_,b)=>rows.filter(x=>x.part===b).length),moved:rows.filter(x=>x.part!==x.b).length,rows};});
const newProd=edges.reduce((a,x)=>mul(a,f(...x.newMultiplier.split("/"))),one),oldProd=edges.reduce((a,x)=>mul(a,f(...x.oldMultiplier.split("/"))),one),kept=edges.filter(x=>x.oldMultiplier===x.newMultiplier);
check("frozen 13 nodes including closure",raw.length===13);
check("uncorrected product is inverse Pythagorean comma",cmp(oldProd,div(one,C))===0);
check("corrected product closes exactly",cmp(newProd,one)===0);
check("each additive edge correction follows affine formula",edges.every(x=>x.correctionMatches));
check("one exact original multiplier survives at i=3",kept.length===1&&kept[0].i===3);
check("corrected edge ratios all distinct",new Set(edges.map(x=>x.newMultiplier)).size===12);
check("He anchors strictly descending within octave",anchors.every((a,i)=>i===0||cmp(anchors[i-1],a)>0)&&cmp(anchors[11],half)>0);
check("Liu final two anchors cross half boundary only at final",liu.slice(0,11).every(a=>cmp(a,half)>0)&&cmp(liu[11],half)<0);
check("conditional retained comma produces 60 and 360 unique states, reset 12",runs.every(x=>x.retainedUnique===x.n&&x.resetUnique===12));
check("conditional 60 counts differ from old printed counts",runs[0].counts.some((n,b)=>n!==jf.chain.filter(x=>x.m===b).length));
return {round:"GZ973",scope:"Frozen GZ353 original-variant 23 table and inferred affine law; extensions are counterfactual diagnostics, not native historical algorithms. Liu final anchor below half of Huangzhong precludes direct use of same octave interval.",checks,summary:{oldProduct:str(oldProd),newProduct:str(newProd),newDistinctRatios:new Set(edges.map(x=>x.newMultiplier)).size,kept,liuLast:str(liu[11]),liuHalfFold:str(mul(liu[11],f(2,1))),runs:runs.map(({rows,...rest})=>rest)},edges,anchors:anchors.map(str),liu:liu.map(str),runs};};
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
console.log(JSON.stringify(calc(read('实验/历推GZ353_实际输出_chatgpt.json'),read('原始证据/GZ743_五子日音双模型与京房六十律相生驻留双序实际输出_chatgpt.json')),null,2));
