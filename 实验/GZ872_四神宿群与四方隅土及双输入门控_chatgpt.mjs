// GZ872 standalone; frozen GZ867 9f9a6fff87bef184c95f4f1a1d8ed575e22f91a6
import {readFileSync} from 'node:fs';
function experiment(d){
const gods=["Agni","Vayu","Varuna","Indra"],dirs=["东","南","西","北"],els=["木","火","金","水","土"];
const av=["氐昴鬼室胃星张","轸娄角翼牛觜亢","参柳尾箕危奎壁","心房女虚井毕斗"],bs=["氐昴鬼室胃星张","翼轸角亢井觜娄","奎箕参柳尾壁危","牛女虚毕心斗房"],cn=["角亢氐房心尾箕","井鬼柳星张翼轸","奎娄胃昴毕觜参","斗牛女虚危室壁"];
const rows=d.rows.map(r=>({cn:r.cn,av:gods[av.findIndex(x=>x.includes(r.cn))],bs:gods[bs.findIndex(x=>x.includes(r.cn))],quadrant:dirs[cn.findIndex(x=>x.includes(r.cn))],tibet:r.dir,element:r.elem}));
const perms=a=>a.length===0?[[]]:a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p]));
const score=(from,to,fl,tl,rs=rows)=>{let c=fl.map(f=>tl.map(t=>rs.filter(r=>r[from]===f&&r[to]===t).length));let all=perms(tl).map(p=>({p,h:rs.filter(r=>p[fl.indexOf(r[from])]===r[to]).length}));return {matrix:c,max:Math.max(...all.map(x=>x.h)),best:all.filter(x=>x.h===Math.max(...all.map(y=>y.h)))}};
const earth=rows.filter(r=>r.element==="土"),non=rows.filter(r=>r.element!=="土");
const comparisons={avChina:score("av","quadrant",gods,dirs),bsChina:score("bs","quadrant",gods,dirs),avTibet:score("av","tibet",gods,dirs,non),bsTibet:score("bs","tibet",gods,dirs,non)};
const earthByGod=Object.fromEntries(gods.map(g=>[g,earth.filter(r=>r.av===g).map(r=>r.cn)])),earthBS=Object.fromEntries(gods.map(g=>[g,earth.filter(r=>r.bs===g).map(r=>r.cn)]));
const coarsened=Array.from({length:16},(_,mask)=>{const rr=rows.map(r=>{let i=["东南","西南","西北","东北"].indexOf(r.tibet);return {...r,joined:i<0?r.tibet:dirs[(i+((mask>>i)&1))%4]}});let s=score("joined","quadrant",dirs,dirs,rr);return {mask,max:s.max,best:s.best}});
const opposite={Vayu:"Indra",Indra:"Vayu",Agni:"Varuna",Varuna:"Agni"};
const times=["Vayu","Agni","Indra","Varuna"],priority=times.flatMap(t=>times.map(n=>({time:t,star:n,result:t===n||opposite[t]===n?t:null})));
const stats={avbs:rows.filter(r=>r.av===r.bs).length,swaps:rows.filter(r=>r.av!==r.bs).map(r=>r.cn),earthByGod,earthBS,coarseMax:Math.max(...coarsened.map(x=>x.max)),coarseBest:coarsened.filter(x=>x.max===Math.max(...coarsened.map(y=>y.max))),resolved:priority.filter(r=>r.result).length,allTimeDiff:priority.filter(r=>r.time!==r.star&&r.result).length};
const checks={all28:rows.length===28&&new Set(rows.map(r=>r.cn)).size===28,partition:[av,bs,cn].every(v=>v.every(x=>x.length===7)&&new Set(v.join("")).size===28),avbs26:stats.avbs===26&&stats.swaps.join(",")==="井,牛",avCN10:comparisons.avChina.max===10,bsCN11:comparisons.bsChina.max===11,avTib13:comparisons.avTibet.max===13,bsTib13:comparisons.bsTibet.max===13,earth4:earth.length===4,earthSplit:Object.values(earthByGod).filter(x=>x.length).length===3&&Object.values(earthBS).filter(x=>x.length).length===3,coarse20:stats.coarseMax===20&&stats.coarseBest.length===1,priority8:stats.resolved===8&&stats.allTimeDiff===4};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return {scope:"AVPar57 lists follow Modak's conditional normalization (solar deity alias uncertain); BS32 Sanskrit corrected against Iyer duplicate; frozen Tibetan mapping not new primary Tibetan text; priority partial, not earthquake prediction.",rows,comparisons,coarsened,priority,stats,checks}
}
console.log(JSON.stringify(experiment(JSON.parse(readFileSync(new URL('../原始证据/GZ867_藏汉十二望宿与二十八宿分组跨层判别实际输出_chatgpt.json',import.meta.url),'utf8'))),null,2));
