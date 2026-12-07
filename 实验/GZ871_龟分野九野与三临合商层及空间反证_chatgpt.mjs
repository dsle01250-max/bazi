// GZ871 standalone; frozen GZ870 0b5f9694a130e98d8b36d5aa68e6bc3b7084bb65, GZ867 9f9a6fff87bef184c95f4f1a1d8ed575e22f91a6
import {readFileSync} from 'node:fs';
function experiment(a,b){
const dirs=["中","东","东南","南","西南","西","西北","北","东北"],seq=a.rows.filter(r=>r.cn!=="牛").map(r=>r.cn),cnGroups=["角亢氐","房心尾","张翼轸","鬼柳星","觜参井","胃昴毕","壁奎娄","女虚危室","箕斗牛"];
const mod=(n,m)=>(n%m+m)%m;
const rows=seq.map((cn,i)=>{const z=a.rows.find(r=>r.cn===cn),t=b.rows.find(r=>r.cn===cn);return {cn,i,kurma:dirs[Math.floor(i/3)],china:dirs[cnGroups.findIndex(g=>g.includes(cn))],tibet:t.dir,tibetElement:t.elem,role:z.role,nkRole:z.nkRole,triad:i%9}});
const transforms=Array.from({length:16},(_,k)=>{let sign=k<8?1:-1,shift=k%8;const map=d=>d==="中"?d:dirs[1+mod(sign*(dirs.indexOf(d)-1)+shift,8)];return {sign,shift,hit:rows.filter(r=>map(r.kurma)===r.china).length}});
const matrix=dirs.map(d=>dirs.map(e=>rows.filter(r=>r.kurma===d&&r.china===e).length));
const maxAssignment=(m,i=0,mask=0)=>i===m.length?0:Math.max(...m[i].map((v,j)=>mask&(1<<j)?-Infinity:v+maxAssignment(m,i+1,mask|(1<<j))));
const roles=["before","mid","after"];
const groups=dirs.map(d=>{const rr=rows.filter(r=>r.kurma===d);return {dir:d,names:rr.map(r=>r.cn),china:[...new Set(rr.map(r=>r.china))],tibet:[...new Set(rr.map(r=>r.tibet))],role:[...new Set(rr.map(r=>r.role))],nkRole:[...new Set(rr.map(r=>r.nkRole))],nkCounts:roles.map(k=>rr.filter(r=>r.nkRole===k).length),residue:rr.map(r=>r.triad)}});
const stats={direct:rows.filter(r=>r.kurma===r.china).length,bestD8:Math.max(...transforms.map(r=>r.hit)),bestD8s:transforms.filter(r=>r.hit===Math.max(...transforms.map(s=>s.hit))),maxUnrestricted:maxAssignment(matrix),chinaPure:groups.filter(g=>g.china.length===1).length,rolePure:groups.filter(g=>g.role.length===1).length,nkPure:groups.filter(g=>g.nkRole.length===1).length,tibetPure:groups.filter(g=>g.tibet.length===1).length,uniquePairs:new Set(rows.map(r=>r.kurma+":"+r.triad)).size,cnCounts:dirs.map(d=>rows.filter(r=>r.china===d).length),all27:rows.length,roleGroupCounts:roles.map(k=>groups.filter(g=>g.role.length===1&&g.role[0]===k).length),china28Counts:cnGroups.map(s=>s.length)};
const checks={all27:stats.all27===27&&new Set(seq).size===27,china28:stats.china28Counts.reduce((s,n)=>s+n,0)===28,china27:stats.cnCounts.join(",")==="3,3,3,3,3,3,3,4,2",direct3:stats.direct===3,spatial12:stats.bestD8===12&&stats.bestD8s.length===1,arbitrary17:stats.maxUnrestricted===17,noChinaGroup:stats.chinaPure===0,roleAll9:stats.rolePure===9,role243:stats.roleGroupCounts.join(",")==="2,4,3",nkNone:stats.nkPure===0,tibet5:stats.tibetPure===5,joint27:stats.uniquePairs===27};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return {scope:"Named mansion identity conditional, exclude 牛 in China for comparison (not native removal); Tibetan representative 女 of merged index, not recovery of 牛; D8 acts only directions, arbitrary permutation upper bound not native transform. Residue i mod9 is mathematical address, not evidence of dasha use in Kurma.",dirs,cnGroups,rows,groups,matrix,transforms,stats,checks}
}
const read=p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8'));
console.log(JSON.stringify(experiment(read("原始证据/GZ870_昼夜相位临合重编码与牛宿余数及汉译异文实际输出_chatgpt.json"),read("原始证据/GZ867_藏汉十二望宿与二十八宿分组跨层判别实际输出_chatgpt.json")),null,2));
