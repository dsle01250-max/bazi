import fs from "node:fs";
function experiment(a,b){
 const checks=[],check=(n,v)=>{if(!v)throw Error(n);checks.push(n)},mod=(n,m)=>(n%m+m)%m,ring=a.ring;
 const idx=p=>ring.indexOf(p),shift=(p,k)=>ring[mod(idx(p)+k,8)],off=(p,q)=>mod(idx(q)-idx(p),8);
 const star=["","蓬","芮","冲","辅","禽","心","柱","任","英"],gate=["","休","死","伤","杜",null,"开","惊","生","景"];
 const cases=[{id:"Y1-YiChou",s:1,t:1,src:{o:1,v:9,d:2,star:"蓬",gate:"休"}},{id:"N9-YiChou",s:-1,t:1,src:{o:9,v:1,d:8,star:"英",gate:"景"}},{id:"Y1-BingYin",s:1,t:2,src:{o:1,v:8,d:3,star:"蓬",gate:"休"}},{id:"Y1-Bing-day-Gen",s:1,t:26,src:{o:3,v:3,d:9,star:"冲",gate:"伤"}}].map(x=>{
 let row=(x.s===1?a.rows:b.rows).find(r=>r.t===x.t);
 let v=x.s===1?row.v:row.v0,rel=x.s===1?row.vRel:row.v1;
 let model={o:row.o,v,d:row.d,star:star[row.o],gate:gate[row.o]},alternative={...model,v:rel};
 return {...x,model,alternative,match:Object.keys(x.src).filter(k=>x.src[k]===model[k]).length,altMatch:Object.keys(x.src).filter(k=>x.src[k]===alternative[k]).length};
 });
 check("four text examples fixed 20/20 relative 19/20",cases.reduce((s,r)=>s+r.match,0)===20&&cases.reduce((s,r)=>s+r.altMatch,0)===19);
 const day=cases[3],s=day.model,gShift=off(s.o,s.d),vShift=off(s.o,s.v);
 check("Bing Yin day Yin hour is Geng Yin, decan two",a.rows[26].g===6&&a.rows[26].z===2&&a.rows[26].q===2);
 check("Bing day gate offset two star zero",gShift===2&&vShift===0);
 const placements=[{field:"开门",from:6,k:gShift,p:8,kind:"gate"},{field:"天丙",from:8,k:vShift,p:8,kind:"star"},{field:"地丙",from:8,k:0,p:8,kind:"earth"},{field:"天任",from:8,k:vShift,p:8,kind:"star"}].map(r=>({...r,pred:shift(r.from,r.k)}));
 check("four Gen palace placements independent model",placements.every(r=>r.pred===r.p));
 const rigid=Array.from({length:8},(_,k)=>({k,score:placements.filter(r=>shift(r.from,r.kind==="earth"?0:k)===r.p).length}));
 check("rigid upper plate no fit four",Math.max(...rigid.map(r=>r.score))===3);
 const relativeHosts=ring.map(host=>({host,raw:day.alternative.v,display:host,delta:off(s.o,host),score:placements.filter(r=>shift(r.from,r.kind==="star"?off(s.o,host):r.k)===r.p).length}));
 check("relative center host3 only restores visible positions but not raw",relativeHosts.filter(r=>r.score===4).length===1&&relativeHosts.find(r=>r.score===4).host===3&&day.alternative.v===5);
 const literalYin={戊:9,己:8,庚:7,辛:6,壬:5,癸:4,乙:3,丙:2,丁:1},normalizedYin={...literalYin,乙:1,丁:3};
 const yinDifferences=Object.keys(literalYin).filter(k=>literalYin[k]!==normalizedYin[k]);
 check("Yin L54 vs L56 two swapped stems",yinDifferences.join()==="乙,丁"&&literalYin.乙!==cases[1].src.v&&normalizedYin.乙===cases[1].src.v);
 const deitySources=[{id:"Taibai",s:1,anchor:9,obs:[4,3,7,6]},{id:"JingyouYang",s:1,anchor:8,obs:[1,6,4,9]},{id:"JingyouYinCADAL",s:-1,anchor:2,obs:[7,6,4,3]}];
 const offsets=[-1,-2,2,3];
 const deities=deitySources.map(r=>({...r,expected:offsets.map(k=>shift(r.anchor,k*r.s)),sameDirection:offsets.map(k=>shift(r.anchor,k)),numeric:offsets.map(k=>1+mod(r.anchor+k*r.s-1,9))}));
 check("all 12 deity address constraints match yin reversal",deities.every(r=>r.expected.every((v,i)=>v===r.obs[i])));
 check("same direction yin fails all four",deities[2].sameDirection.every((v,i)=>v!==deities[2].obs[i]));
 const mirrored=ring.map(p=>({p,opp:shift(p,4),numeric:10-p}));check("rim opposition equals ten complement",mirrored.every(r=>r.opp===r.numeric));
 // Five-day 60-hour lookup table and repeated 72 nominal seasonal units: distinction only.
 const counts={layout:18,perLayout:60,uniqueLabelPairs:18*60,nominalSeasonUnits:24*3,nominalVisits:24*3*60,ratio:(24*3)/18};
 check("18x60 distinct labels versus 72x60 nominal visits",counts.uniqueLabelPairs===1080&&counts.nominalVisits===4320&&counts.ratio===4);
 return {scope:"Received texts, 1632 signed appended instructions distinct from Song compilation; no original folio inspection. Four textual examples, correlated fields, not independent historical birth/event charts. Conditional Gen=Yin double-hour from named Bing Yin day, not physical date. Raw center vs hosted display kept distinct. Reuse frozen GZ800/GZ626 rows, no whole-table regeneration. Nominal visits not verified calendar scheduling.",checks,cases,placements,rigid,relativeHosts,literalYin,normalizedYin,yinDifferences,deities,mirrored,counts};
}
const a=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ800_太白阴经符使双旋转与丁卯局反证及八神环序实际输出_chatgpt.json","utf8"));
const b=JSON.parse(fs.readFileSync(process.argv[3]||"原始证据/GZ626_阴九局原表与中心时日实际输出_chatgpt.json","utf8"));
console.log(JSON.stringify(experiment(a,b),null,2));
