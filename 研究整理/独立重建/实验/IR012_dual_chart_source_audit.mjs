import {readFileSync} from 'node:fs';
function run(old,a,b,c){
const signs=a.decans.map(r=>r[0]),starts=a.ring.map((_,i)=>a.width.slice(0,i).reduce((s,v)=>s+v,0)),coord=(h,d)=>starts[a.ring.indexOf(h)]+d-1,bs=a.degreeStarts.map(([p,h,d])=>({p,z:coord(h,d)})).sort((x,y)=>x.z-y.z),han=(h,d)=>{let i=bs.findLastIndex(v=>v.z<=coord(h,d));return bs[i<0?bs.length-1:i].p},by=Object.fromEntries(b.rows.map(r=>[r.h,r]));
const projections=[139.5,91,146.5,71.8,107.8,175.2,136.4,232.3,30.3];
const tab=a.records1268.map((r,i)=>({...r,projection:projections[i],song:c.map[r.h],geo:by[r.h].geo,foot:by[r.h].footLast,han:han(r.h,r.d),approx:signs[Math.floor(projections[i]/30)]}));
const direct=[0,3,4,5,6],quoted=[1,2];
const results=old.models.map(m=>{
const t=direct.map(i=>m.checks[i]),q=quoted.map(i=>m.checks[i]),v=m.p["金"]==="瓶",mer=tab.find(r=>r.body==="水星")[m.mode]==="狮",ven=tab.find(r=>r.body==="金星")[m.mode]==="女",moon=tab.find(r=>r.body==="太阴")[m.mode],moonProxy=moon==="蟹";return {mode:m.mode,direct:t,quoted:q,venus1113:v,score1113:t.filter(x=>x.pass).length+Number(v),score1268:Number(mer)+Number(ven),mer,ven,moon,moonProxy}});
const checks={frozen:old.models.map(m=>m.score).join()==="4,4,6,6,3",nine:tab.length===9,score:results.map(r=>r.score1113).join()==="3,3,5,5,2",twoLabels:results.every(r=>r.score1268===2),noUnique:results.every(r=>r.score1113<6),moonSplit:results.find(r=>r.mode==="han").moon==="婬"&&results.filter(r=>r.mode!=="han").every(r=>r.moon==="蟹")};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,results,tab}));return {scope:"Source-type audit and second chart downstream sign transfer; chart positions supplied, no native ephemeris or original image. Not blind.",tab,results,checks};
}
const [old,a,b,c]=["研究整理/独立重建/原始结果/IR011_tenei_chart_assembly.json","原始证据/GZ1148_日本1113女奎宿与金星度主跨层判别输入_chatgpt.json","原始证据/GZ1025_七曜分野与末足取宫竞争及汉书宿度界留出实际输出_chatgpt.json","原始证据/GZ1147_太阴约法同卷分宫歌与宿数角色判别实际输出_chatgpt.json"].map(p=>JSON.parse(readFileSync(p,'utf8')));console.log(JSON.stringify(run(old,a,b,c),null,2));
