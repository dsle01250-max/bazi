// Independent GZ969 exact rational delta. Run from repository root.
import fs from 'node:fs';
const calc = function(prior,jf,ny){
const checks=[],check=(name,ok)=>{if(!ok)throw Error(name);checks.push(name)};
const gcd=(a,b)=>b?gcd(b,a%b):a, frac=(n,d)=>{n=BigInt(n);d=BigInt(d);let g=gcd(n,d);return [n/g,d/g]},mul=(a,b)=>frac(a[0]*b[0],a[1]*b[1]),div=(a,b)=>frac(a[0]*b[1],a[1]*b[0]),str=a=>a.join("/"),num=a=>Number(a[0])/Number(a[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const byG=new Map(jf.chain.filter(x=>x.g<=12).map(x=>[x.g,x])),byM=new Map([...byG.values()].filter(x=>x.g<12).map(x=>[x.m,x])),L=x=>frac(x.num,x.den),down=frac(2,3),up=frac(4,3),oct=frac(2,1),one=frac(1,1);
const rows=prior.edges.flat().map(e=>{const a=byM.get(e.wifeBranch), b=byM.get(e.next%12), c=byG.get(a.g+1);const label=e.direction==="下生"?down:up; const raw=mul(L(a),label);let normalized=raw,octaveLift=0;while(num(normalized)<0.5){normalized=mul(normalized,oct);octaveLift++}while(num(normalized)>1){normalized=div(normalized,oct);octaveLift--}
return {wife:e.wife,son:e.nextName,role:e.element,group:e.group,track:e.d%12===0||e.d%12===8||e.d%12===4?0:1,from:a.name,to:b.name,nextActual:c.name,fromG:a.g,toG:b.g,nextG:c.g,declared:e.direction,rawFactor:str(label),observedFactor:str(div(L(b),L(a))),rawMatches:eq(raw,L(b)),normalizedMatches:eq(normalized,L(b)),unfoldedMatches:eq(normalized,L(c)),octaveLift,reset:a.g===11,closure:e.closure,hanAlternatingLabel:a.g%2===0?"下生":"上生",hanDirectionMatches:(a.g%2===0?"下生":"上生")===e.direction};});
const seam=div(L(byG.get(0)),L(byG.get(12))),C=frac(531441,524288);const roleMap=ny.sex.map(e=>({i:e.i,branch:e.i%12,pipe:byM.get(e.i%12).name,role:e.element})); const nKeys=new Set(roleMap.map(x=>x.branch+":"+x.role)).size;
const pairs=prior.edges[0].map((e,i)=>{const a=rows[i],b=rows[i+15];return {a:a.from+"→"+a.to,b:b.from+"→"+b.to,rawLabelsOpposite:a.declared!==b.declared,reset:a.reset||b.reset,ratioBoverA:str(div(frac(...b.observedFactor.split("/")),frac(...a.observedFactor.split("/"))))}});
check("reuse 30 labelled edges and 13 exact frozen pitches",rows.length===30&&byG.size===13);
check("all wife-son steps are +7 in branch coordinates",rows.every(r=>byM.get((byG.get(r.fromG).m+7)%12).g===r.toG));
check("all 30 normalized directions map to actual next unfolded pitch",rows.every(r=>r.unfoldedMatches));
check("25 exact base-pitch edges, 5 seam resets",rows.filter(r=>r.rawMatches).length===25&&rows.filter(r=>r.reset).length===5);
check("normalization alone cannot erase comma",rows.filter(r=>r.normalizedMatches).length===25&&rows.filter(r=>r.reset).every(r=>!r.normalizedMatches&&r.octaveLift===1));
check("all seam next pitches are Zhishi, not Huangzhong",rows.filter(r=>r.reset).every(r=>r.nextActual==="執始"&&r.to==="黃鐘"));
check("reset quotient is Pythagorean comma",eq(seam,C));
check("Han alternating label matches 15/30",rows.filter(r=>r.hanDirectionMatches).length===15);
check("12 branch x 5 role unique 60",nKeys===60);
check("all counterpart raw directions opposite",pairs.every(p=>p.rawLabelsOpposite));
check("five seam counterpart pairs break simple octave ratio",pairs.filter(p=>p.reset).length===5&&pairs.filter(p=>!p.reset).every(p=>["2/1","1/2"].includes(p.ratioBoverA))&&pairs.filter(p=>p.reset).every(p=>!["2/1","1/2"].includes(p.ratioBoverA)));
return {round:"GZ969",scope:"Exact rational comparison of frozen GZ968 wife-son labels and GZ743 ideal pitch lengths, not reconstructed measured instruments or dated calendar. 30 includes two mathematical closure edges. GZ614 role grid reused.",checks,rows,summary:{rawMatches:rows.filter(r=>r.rawMatches).length,normalizedMatches:rows.filter(r=>r.normalizedMatches).length,unfoldedMatches:rows.filter(r=>r.unfoldedMatches).length,hanDirectionMatches:rows.filter(r=>r.hanDirectionMatches).length,seamCount:rows.filter(r=>r.reset).length,seamRatio:str(seam),seamCents:1200*Math.log2(num(seam)),roleGrid:nKeys},pairs,roleMap};};
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
console.log(JSON.stringify(calc(read('原始证据/GZ968_纳音双轨律吕方向与六子压缩信息损失实际输出_chatgpt.json'),read('原始证据/GZ743_五子日音双模型与京房六十律相生驻留双序实际输出_chatgpt.json'),read('原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json')),null,2));
