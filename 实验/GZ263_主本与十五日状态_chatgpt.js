function audit(){
const mod=(a,b)=>((a%b)+b)%b;
const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",E=["木","火","土","金","水"],Nmap={1:"土",3:"火",5:"水",7:"金",9:"木"},BE=["水","土","木","木","土","火","火","土","金","金","土","水"];
const P=Array.from({length:60},(_,i)=>{let s=i%10,b=i%12,n=Nmap[1+mod([6,7,4,5,2,3][b%6]-s,10)];return {i,s,b,n,e:E[Math.floor(s/2)],be:BE[b],name:S[s]+B[b]}});
const byName=Object.fromEntries(P.map(p=>[p.name,p]));
const F=(s,b)=>mod(2*s+2+mod(b-2,12),10),H=(s,b)=>mod(2*s+b,10);
const starts={木:11,火:2,土:8,金:5,水:8};
const phase=(e,b)=>mod(b-starts[e],12);
const homeSets=[["水","月",["甲申","丙子","壬戌","癸亥"]],["火","时",["丙寅","戊午","甲辰","乙巳"]],["木","月",["己亥","辛卯","甲寅","庚寅"]],["金","时",["辛巳","癸酉","庚申","壬申"]]];
const same=(e,p)=>p.n===e, hybrid=(e,p)=>p.n===e||(p.e===e&&p.be===e);
const records=homeSets.flatMap(([e,edge,ns])=>ns.map(name=>{let p=byName[name];return{e,edge,name,n:p.n,stem:p.e,branch:p.be,phase:phase(e,p.b),same:same(e,p),hybrid:hybrid(e,p),anchors:P.filter(q=>q.n===e&&(edge==="月"?F(q.s,p.b):H(q.s,p.b))===p.s).map(q=>q.name)}}));
const variants=homeSets.map(([e,edge,ns])=>{const r=P.filter(p=>P.some(q=>q.n===e&&(edge==="月"?F(q.s,p.b):H(q.s,p.b))===p.s));const a=r.filter(p=>same(e,p)),b=r.filter(p=>hybrid(e,p)),c=r.filter(p=>hybrid(e,p)&&[0,2,3,4].includes(phase(e,p.b)));return {e,edge,reachable:r.length,nayin:a.map(p=>p.name),hybrid:b.map(p=>p.name),hybridPhase:c.map(p=>p.name),extra:c.filter(p=>!ns.includes(p.name)).map(p=>p.name),missing:ns.filter(n=>!c.some(p=>p.name===n))}});
const seals=[["金","乙丑"],["木","癸未"],["水","壬辰"],["火","甲戌"],["土","丙辰"]].map(([e,name])=>{let p=byName[name];return {e,name,n:p.n,phase:phase(e,p.b),candidates:P.filter(q=>q.n===e&&q.b===p.b).map(q=>q.name)}});
const gate=p=>["进","交","退","伏"][Math.max(0,p.i%15-11)];
const states=Object.fromEntries(["进","交","退","伏"].map(g=>[g,P.filter(p=>gate(p)===g).map(p=>p.name)]));
const explicit=["丙子","丁丑","戊寅","辛卯","壬辰","癸巳","丙午","丁未","戊申","辛酉","壬戌","癸亥"];
const gateCheck=explicit.filter((x,i)=>gate(byName[x])===["交","退","伏"][i%3]).length;
const viaCRT=p=>{const r=mod(6*p.s+10*p.b,15);return ["进","交","退","伏"][Math.max(0,r-11)]};
const invariant=Array.from({length:60},(_,k)=>k).filter(k=>P.every(p=>gate(p)===gate(P[(p.i+k)%60])));
let middle={nayinKill:0,stemKill:0,both:0,disagree:0,nayinForward:0,nayinReverse:0};
const kill=(a,b)=>mod(E.indexOf(b)-E.indexOf(a),5)===2;
const YM=P.flatMap(y=>P.filter(m=>m.s===F(y.s,m.b)).map(m=>[y,m]));
const DH=P.flatMap(d=>P.filter(h=>h.s===H(d.s,h.b)).map(h=>[d,h]));
for(const m of P)for(const d of P){let a=kill(d.n,m.n),b=kill(d.e,m.e);middle.nayinKill+=+a;middle.stemKill+=+b;middle.both+=+(a&&b);middle.disagree+=+(a!==b);middle.nayinForward+=+a;middle.nayinReverse+=+kill(m.n,d.n)}
let edges={total:0,pass:[0,0,0],allPass:0,onlyOuterPass:0,allThreeGatePass:0,allThreeGateAndNayinPass:0};
for(const [y,m] of YM)for(const [d,h] of DH){let a=[!kill(m.n,y.n),!kill(d.n,m.n),!kill(h.n,d.n)];edges.total++;a.forEach((v,i)=>edges.pass[i]+=+v);edges.allPass+=+a.every(Boolean);edges.onlyOuterPass+=+(a[0]&&a[2]);let g=[m,d,h].every(p=>gate(p)==="进");edges.allThreeGatePass+=+g;edges.allThreeGateAndNayinPass+=+(g&&a.every(Boolean))}
return{records,homeSummary:{nayin:records.filter(r=>r.same).length,hybrid:records.filter(r=>r.hybrid).length,phase:records.filter(r=>[0,2,3,4].includes(r.phase)).length,reachable:records.filter(r=>r.anchors.length>0).length,extra:variants.reduce((a,b)=>a+b.extra.length,0)},variants,seals,gate:{counts:Object.fromEntries(Object.entries(states).map(([k,v])=>[k,v.length])),exceptionMatch:gateCheck,starts:[0,15,30,45].map(i=>P[i].name),exceptions:states,crtMatch:P.filter(p=>viaCRT(p)===gate(p)).length,invariant,quarterStemBranch:{stem:"i+15 => s+5",branch:"i+15 => b+3"},fourYearShiftMod15:1461%15,twentyYearShiftMod15:7305%15},middle,edges};
}
console.log(JSON.stringify(audit(),null,2));
