// GZ868 standalone; frozen input SHA 9f9a6fff87bef184c95f4f1a1d8ed575e22f91a6
import {readFileSync} from 'node:fs';
function experiment(d){
const mod=(a,m)=>((a%m)+m)%m;
const M=d.months.map(m=>({month:m.month,cn:m.cn,t:d.rows[m.i].t27}));
const name=Array.from({length:27},(_,i)=>d.rows.filter(r=>r.t27===i&&r.cn!=="牛")[0].cn);
const chinese=[...d.rows].filter(r=>r.cn!=="牛").sort((a,b)=>a.oldCNindex-b.oldCNindex).map(r=>r.cn);
const ash=d.rows.find(r=>r.cn==="娄").t27;
const dist=(p,i)=>{let x=mod(p-i*80,2160);return x<=80?0:Math.min(x-80,2160-x)};
const rows=M.map(m=>{let p=mod(ash*80+6*(300+180+(m.month-1)*30),2160);let q=Math.floor(p/80);return {...m,p,actual:name[q],boundary:p%80===0,delta6:dist(p,m.t)}});
const variants=[0,7,8,9,10].map(a=>({a,strict:rows.filter(r=>Math.floor(mod(r.p+a*6,2160)/80)===r.t).length,closed:rows.filter(r=>dist(mod(r.p+a*6,2160),r.t)===0).length,max6:Math.max(...rows.map(r=>dist(mod(r.p+a*6,2160),r.t)))}));
const scan=Array.from({length:2160},(_,s)=>({s,closed:rows.filter(r=>dist(mod(r.p+s,2160),r.t)===0).length,max6:Math.max(...rows.map(r=>dist(mod(r.p+s,2160),r.t)))}));
const best=Math.min(...scan.map(x=>x.max6)),max=Math.max(...scan.map(x=>x.closed));
const day=M.flatMap(m=>Array.from({length:30},(_,i)=>{let day=i+1,k=day-15;return {month:m.month,day,cn:chinese[mod(chinese.indexOf(m.cn)+k,27)],tib:name[mod(m.t+k,27)],shortcut:chinese[mod(chinese.indexOf(m.cn)+day+12,27)]}}));
const seams=M.map((m,i)=>{let n=M[(i+1)%12],last=mod(m.t+15,27),next=mod(n.t-14,27);return {month:m.month,gap:mod(n.t-m.t,27),jump:mod(next-last,27),last:name[last],next:name[next]}});
const stats={maxClosed:max,bestClosed:scan.filter(r=>r.closed===max).map(r=>r.s),minimax6:best,minimax:scan.filter(r=>r.max6===best).map(r=>r.s),sequenceSame:name.filter((n,i)=>n===chinese[i]).length,daySame:day.filter(r=>r.cn===r.tib).length,shortcutSame:day.filter(r=>r.cn===r.shortcut).length,seamsSame:seams.filter(r=>r.jump===0).length,seamsNext:seams.filter(r=>r.jump===1).length};
const checks={source12:rows.length===12,source27:name.length===27&&new Set(name).size===27,originalFloor8:variants[0].strict===8,closed9:variants[0].closed===9,freeClosed9:max===9&&stats.bestClosed.join(",")==="0,20",minimax5:best===30&&stats.minimax.join(",")==="2150",boundPair:rows[6].delta6===40&&rows[11].delta6===20,phugpa5:variants[2].closed===5,tsurphu5:variants[1].closed===5,order25:stats.sequenceSame===25,day333:stats.daySame===333,shortcut360:stats.shortcutSame===360,seams9and3:stats.seamsSame===9&&stats.seamsNext===3};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({stats,checks}));return {scope:"Ideal mean opposition at zodiac/definition point, not true full moon; 1/6 degree units; compare fixed nominal 30 lunar day template only, Tibetan day progression transplanted as counterfactual, not native Tibetan calendar. Source GZ867 frozen translations conditional.",name,chinese,rows,variants,scan,day,seams,stats,checks}
}
const d=JSON.parse(readFileSync(new URL('../原始证据/GZ867_藏汉十二望宿与二十八宿分组跨层判别实际输出_chatgpt.json',import.meta.url),'utf8'));
console.log(JSON.stringify(experiment(d),null,2));
