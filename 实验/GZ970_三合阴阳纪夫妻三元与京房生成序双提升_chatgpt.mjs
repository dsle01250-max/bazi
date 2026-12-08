// GZ970 independent delta; frozen GZ754/GZ743 data, run from repo root.
import fs from 'node:fs';
const calc = function(prior,jf){
const mod=(n,m)=>(n%m+m)%m,checks=[],check=(n,v)=>{if(!v)throw Error(n);checks.push(n)},A=b=>Math.floor(b/2)%2,H=b=>Math.floor(b/6),P=b=>b%2,S=b=>b%3,season=b=>["仲","季","孟"][S(b)];
const branchRows=Array.from({length:12},(_,b)=>({b,branch:"子丑寅卯辰巳午未申酉戌亥"[b],track:A(b),half:H(b),parity:P(b),season:season(b)}));
const cross=Array.from({length:2},(_,a)=>Array.from({length:2},(_,h)=>branchRows.filter(x=>x.track===a&&x.half===h).length));
const dihedral=Array.from({length:24},(_,i)=>{let dir=i<12?1:-1,shift=i%12;let same=branchRows.filter(x=>A(x.b)===H(mod(dir*x.b+shift,12))).length;return {dir,shift,same}});
const jMap=new Map(jf.chain.map(x=>[x.g,x]));
const rows=prior.cycles.flatMap((c,t)=>c.groups.flatMap((g,j)=>g.ids.map((d,i)=>{
const stage=Math.floor(i/2),p=i%2,k=3*j+stage,b=d%12,col=2-stage,row=mod(3+2*j,5),gPlus=mod(6*t+8*k+7*p,60),gMinus=mod(6*t-4*k-5*p,60);
return {t,j,stage,p,k,d,b,name:g.names[i],element:g.element,season:season(b),track:A(b),half:H(b),col,row,plus:{g:gPlus,pipe:jMap.get(gPlus).name,m:jMap.get(gPlus).m,same:jMap.get(gPlus).m===b},minus:{g:gMinus,pipe:jMap.get(gMinus).name,m:jMap.get(gMinus).m,same:jMap.get(gMinus).m===b}}})));
const chains=[0,1].map(t=>rows.filter(x=>x.t===t));
const nextSteps=chains.flatMap(c=>c.map((x,i)=>{let y=c[(i+1)%30];return {t:x.t,from:x.name,to:y.name,kind:x.p===0?"marriage":"birth",seasonStep:mod(S(y.b)-S(x.b),3),plusStep:mod(y.plus.g-x.plus.g,60),minusStep:mod(y.minus.g-x.minus.g,60),closure:i===29}}));
const coordKeys=f=>new Set(branchRows.map(f)).size;
check("two native yin-yang partitions cross 4/2/2/4",JSON.stringify(cross)==="[[4,2],[2,4]]");
check("no rotation or reflection identifies the two partitions",Math.max(...dihedral.map(x=>x.same))<12);
check("track-parity-season gives 12 unique branch addresses",coordKeys(x=>`${x.track}:${x.parity}:${x.season}`)===12);
check("track-half-parity alone gives eight addresses",coordKeys(x=>`${x.track}:${x.half}:${x.parity}`)===8);
check("track constant and direction determined by stage middle flip",rows.every(x=>x.track===x.t&&x.half===(x.t^(x.stage===1?1:0))));
check("both spouses move +1 season phase on each interleaved edge",nextSteps.every(x=>x.seasonStep===1));
check("male-only moves -1 season phase",chains.every(c=>c.filter(x=>x.p===0).every((x,i,a)=>mod(S(a[(i+1)%15].b)-S(x.b),3)===2)));
check("GZ757 matrix coordinates from stage and group",rows.every(x=>mod(2*(x.row+x.col)+x.p,10)===x.d%10));
check("both conditional fifth-index lifts are bijective",["plus","minus"].every(k=>new Set(rows.map(x=>x[k].g)).size===60));
check("two lifts preserve ideal 12-branch quotient",rows.every(x=>mod(7*x.plus.g,12)===x.b&&mod(7*x.minus.g,12)===x.b));
check("spouse and birth lifts differ at spouse only",nextSteps.every(x=>x.kind==="marriage"?x.plusStep===7&&x.minusStep===55:x.plusStep===1&&x.minusStep===1));
check("actual Jingfang sorted base blocks match 53/60 under each lift",["plus","minus"].every(k=>rows.filter(x=>x[k].same).length===53));
check("seven mismatches are final generation indices 53..59",["plus","minus"].every(k=>rows.filter(x=>!x[k].same).map(x=>x[k].g).sort((a,b)=>a-b).join(",")==="53,54,55,56,57,58,59"));
check("two lifts differ for at least one address",rows.some(x=>x.plus.g!==x.minus.g));
const summary={cross,dihedralMax:Math.max(...dihedral.map(x=>x.same)),fullAddressKeys:coordKeys(x=>`${x.track}:${x.parity}:${x.season}`),partialAddressKeys:coordKeys(x=>`${x.track}:${x.half}:${x.parity}`),sameLift:rows.filter(x=>x.plus.g===x.minus.g).length,actualMatches:{"plus":53,"minus":53},unwrappedPerRole:{plus:24,minus:-12},unwrappedPerTrack:{plus:120,minus:-60},seamDiff:jf.chain.filter(x=>x.m!==mod(7*x.g,12)).map(x=>({g:x.g,name:x.name,ideal:mod(7*x.g,12),actual:x.m}))};
return {round:"GZ970",scope:"Frozen GZ754 memberships, GZ743 actual sorted base-block addresses; conditional lifts of fifth index, not native sound lengths or dated calendar. Final edges mathematically closed.",checks,summary,branchRows,dihedral,rows,nextSteps};
};
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
console.log(JSON.stringify(calc(read('原始证据/GZ754_翼玄隔八纳音与十二土锚顺数停止原术复原实际输出_chatgpt.json'),read('原始证据/GZ743_五子日音双模型与京房六十律相生驻留双序实际输出_chatgpt.json')),null,2));
