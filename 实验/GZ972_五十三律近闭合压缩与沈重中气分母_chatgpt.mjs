// GZ972 independent compressed-order delta; run from repo root.
import fs from 'node:fs';
const calc = function(jf,old,table){
const checks=[],check=(n,v)=>{if(!v)throw Error(n);checks.push(n)},gcd=(a,b)=>b?gcd(b,a%b):a,f=(n,d)=>{n=BigInt(n);d=BigInt(d);let g=gcd(n,d);return [n/g,d/g]},div=(a,b)=>f(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>f(a[0]**BigInt(n),a[1]**BigInt(n)),cmp=(a,b)=>a[0]*b[1]>b[0]*a[1]?1:a[0]*b[1]<b[0]*a[1]?-1:0,str=a=>a.join("/"),cents=a=>1200*Math.log2(Number(a[0])/Number(a[1]));
const base=jf.chain.filter(x=>x.g<53).sort((a,b)=>a.i-b.i),E=f(3n**53n,2n**84n),L=x=>f(x.num,x.den),half=f(1,2);
const groups=base.map((x,i)=>{const members=Array.from({length:Math.floor((359-x.g)/53)+1},(_,k)=>x.g+53*k).filter(g=>g!==359);const gap=div(L(x),i===52?half:L(base[i+1])),spread=pow(E,members.length-1);return {g:x.g,name:x.name,part:x.m,members,n:members.length,gap:str(gap),gapCents:cents(gap),spread:str(spread),spreadCents:cents(spread),separated:cmp(spread,gap)<0};});
const order=groups.flatMap(x=>x.members).concat(359),orderNormal=order.filter(x=>x!==359);orderNormal.splice(1,0,359);
const counts=Array.from({length:12},(_,m)=>groups.filter(x=>x.part===m).reduce((a,x)=>a+x.n,0)+Number(m===11));
const boundaries=[];let cursor=0;for(let m=0;m<12;m++){boundaries.push({m,start:cursor,n:counts[m],end:cursor+counts[m],base:jf.chain.find(x=>x.g<12&&x.m===m).name});cursor+=counts[m]}
const source=table.sourceExamples.map(x=>({m:x.m,n:counts[x.m],days:x.days,each:str(f(x.days,counts[x.m])),original:x.each}));
const transfers=jf.chain.map(x=>{const i=order.indexOf(x.g),b=boundaries.find(b=>i>=b.start&&i<b.end),k=i-b.start;const dayTotal=jf.chain.filter(y=>y.m===x.m).reduce((a,y)=>a+y.days,0),oldBase=jf.chain.find(y=>y.g<12&&y.m===x.m).start,oldOffset=x.start-oldBase;return {g:x.g,name:x.name,oldPart:x.m,newPart:b.m,oldOffset,oldPartDays:dayTotal,k,n:b.n,normalizedOld:str(f(oldOffset,dayTotal)),normalizedNew:str(f(k,b.n)),samePhase:cmp(f(oldOffset,dayTotal),f(k,b.n))===0};});
const samePhase=transfers.filter(x=>x.samePhase).length;
check("53 frozen distinct base anchors",base.length===53);
check("53-fifth comma is positive",cmp(E,f(1,1))>0);
check("groups all separated with exact inequalities",groups.every(x=>x.separated));
check("41 seven-state groups 12 six-state groups before terminal",groups.filter(x=>x.n===7).length===41&&groups.filter(x=>x.n===6).length===12);
check("conditional terminal sequence exact order 360/360",order.every((g,i)=>g===old.terminal.order[i]));
check("ordinary sequence differs only moving terminal from last to second",orderNormal.every((g,i)=>g===old.baseline.order[i]));
check("direct group counts match all 12 printed denominators",counts.every((n,i)=>n===old.printed[i]));
check("old 60 states retain same part addresses",transfers.every(x=>x.oldPart===x.newPart));
check("old normalized phases not preserved wholesale",samePhase<60);
check("printed source two sample fractions",source[0].each==="31/34"&&source[1].each==="10/9");
return {round:"GZ972",scope:"Compressed 53-residue construction from frozen GZ743 first 53 pitches and GZ744 orders; terminal exception is inherited, not a new independently discovered historical law. Time-transfer comparison uses normalized old GZ743 residence fractions and new Sui equal subdivisions, not actual dates.",checks,summary:{epsilon:str(E),epsilonCents:cents(E),groupCounts:{six:12,seven:41,terminal:1},allSeparated:53,orderMatches:360,denominatorMatches:12,oldPartMatches:60,samePhase},groups,boundaries,source,transfers};};
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
console.log(JSON.stringify(calc(read('原始证据/GZ743_五子日音双模型与京房六十律相生驻留双序实际输出_chatgpt.json'),read('原始证据/GZ744_六十律驻留不可识别与沈重三百六十律终律边界实际输出_chatgpt.json'),read('原始证据/GZ745_沈重三百六十律原名终律原证与纪元季土交叉检验实际输出_chatgpt.json')),null,2));
