import {readFileSync} from 'node:fs';
function audit(x,y,z){
const branch="子丑寅卯辰巳午未申酉戌亥",d=x.rows.map(r=>r.D),B=x.rows.map(r=>r.B),host=k=>k>=1&&k<=6?"日":"月",mod=n=>(n%12+12)%12;
const rows=y.phases.map(r=>{let i=branch.indexOf(r.b),j=typeof r.j==="number"?r.j:branch.indexOf(r.j);return{...r,i,j,monthGeneral:branch[j],D:[d[i],d[j]],B:[B[i],B[j]],host:[host(i),host(j)],sameLord:d[i]===d[j],swapHost:host(i)!==host(j),sameB:B[i]===B[j],normalizedJ:mod(j-(r.c-1)),normalizedLord:d[mod(j-(r.c-1))]};});
const stat=[1,2].map(c=>{let q=rows.filter(r=>r.c===c);return{c,lord:q.filter(r=>r.sameLord).length,host:q.filter(r=>r.swapHost).length,sameRole:q.filter(r=>r.sameLord&&r.swapHost).length,sameB:q.filter(r=>r.sameB).length,exceptions:q.filter(r=>!r.sameLord).map(r=>[r.b,r.monthGeneral,...r.D])};});
const pairs=Array.from({length:6},(_,n)=>({n,solar:6-n,lunar:mod(7+n),D:[d[6-n],d[mod(7+n)]],B:[B[6-n],B[mod(7+n)]]}));
const checks={source24:rows.length===24,greekIndianChineseLordReuse:x.rows.every(r=>d[r.b]===z.p[z.lords[r.z]]),phaseFormula:rows.every(r=>r.j===mod(r.c-r.i)),pairedRanks:pairs.every((r,i)=>i===0?r.D.join("")==="日月":r.D[0]===r.D[1]),c1Lord:stat[0].lord===10,c1Host:stat[0].host===12,c2Lord:stat[1].lord===2,c2Host:stat[1].host===10,c2NoJoint:stat[1].sameRole===0,normalization:rows.every(r=>r.normalizedJ===mod(1-r.i)),distinctB:pairs.every(r=>r.B[0]!==r.B[1])};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return{scope:"composition of frozen coordinate tables; standard idealized jie/zhongqi phase, not native historical calendar or actual time ruler; solar/lunar domicile domains not geographic day/night; phase correction algebra not evidence for applying to natal chart",rows,stat,pairs,checks};}

const sources=[{"path":"原始证据/GZ1068_阿拉伯五星主客与四元素补址及中国四土转季同类实际输出_chatgpt.json","blob":"9981e7c87311f2b560a2e81db8a9bfa068395437"},{"path":"原始证据/GZ935_正化进退化有向位移与月建月将坐标门控实际输出_chatgpt.json","blob":"617be080d69344879dc3d3e3bd178d82b9a74448"},{"path":"原始证据/GZ1198_七曜友敌宫位生成与迟疾因果方向分离实际输出_chatgpt.json","blob":"bb829c19f0f4642301c251704933150a1f513e2b"}];
const x=sources.map((r,i)=>JSON.parse(readFileSync(process.argv[i+2]||r.path,'utf8')));
console.log(JSON.stringify({sources,...audit(...x)},null,2));
