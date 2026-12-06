import fs from "node:fs";
function experiment(a,b){
 const checks=[],ck=(s,v)=>{if(!v)throw Error(s);checks.push(s)},mod=(n,m)=>(n%m+m)%m;
 const names=["上","中","下"],branches=[..."子丑寅卯辰巳午未申酉戌亥"],stems=[..."甲乙丙丁戊己庚辛壬癸"],day=86400,hour=7200;
 const yuan=d=>Math.floor(mod(d,15)/5),phase=s=>yuan(Math.floor(s/day));
 const count=(start,len)=>{const result=[0,0,0];let t=start,end=start+len;while(t<end){let k=phase(t),boundary=(Math.floor(t/(5*day))+1)*5*day,next=Math.min(end,boundary);result[k]+=next-t;t=next}return result};
 const sourceHeads=[[0,15,30,45],[5,20,35,50],[10,25,40,55]];
 ck("twelve heads agree with four Zhong Meng Ji sets",sourceHeads.every((arr,k)=>arr.every(d=>mod(d,5)===0&&yuan(d)===k&&mod(d,12)%3===([0,2,1][k]))));
 const samples=Array.from({length:180},(_,i)=>({start:i,d14:count(i*hour,14*day).map(v=>v/hour),d15:count(i*hour,15*day).map(v=>v/hour),d16:count(i*hour,16*day).map(v=>v/hour)}));
 ck("all 180 start phases at nominal 15 days exactly 60 each",samples.every(r=>r.d15.every(v=>v===60)));
 ck("14/16 days phasewise deficit or excess total12",samples.every(r=>r.d14.every(v=>v>=48&&v<=60)&&r.d16.every(v=>v>=60&&v<=72)&&r.d14.reduce((s,x)=>s+x,0)===168&&r.d16.reduce((s,x)=>s+x,0)===192));
 const split=Array.from({length:15},(_,i)=>({i,day:11+i,yuan:names[yuan(11+i)],ju:[8,5,2][yuan(11+i)]}));
 ck("LiChun second day of lower yuan gives lower4 upper5 middle5 lower1",split.map(x=>x.yuan).join("")==="下下下下上上上上上中中中中中下"&&count(11*day,15*day).every(v=>v===5*day));
 const src={daxue:[4,7,1],dongzhi:[1,7,4]};
 const bins=Array.from({length:12},(_,h)=>({h,branch:branches[h],pillar:stems[h%10]+branches[h],exact:h<5?`阴${src.daxue[0]}`:`阳${src.dongzhi[0]}`,midnight:"阳1",nextHead:"阴4",beforeLower:h<5?"阴1":"阳1"}));
 ck("Jiazi Si boundary literal model and midnight disagreement five bins",bins[4].exact==="阴4"&&bins[5].exact==="阳1"&&bins.filter(r=>r.exact!==r.midnight).length===5);
 ck("Shanghai lower versus received upper distinct preevent label",bins.filter(r=>r.exact!==r.beforeLower).length===5);
 // 1796 modern UT table, 116.4 E conventional illustrative longitude; no Qing clock claim.
 ck("reused GZ794 anchor",a.jd===2377391&&mod(a.jd+49,60)===0);
 const ut=1*3600+9*60+22,ut2=11*3600+45*60+31;
 const clocks=[{name:"UT+8",offset:28800},{name:"116.4E LMT",offset:116.4*240}].map(r=>{let seconds=ut+r.offset,branch=Math.floor((seconds+3600)/hour)%12;return {...r,seconds,branch,branchName:branches[branch],pillar:stems[branch]+branches[branch],thresholdMargin:seconds-9*3600}});
 ck("same event hour label differs under clock definitions",clocks[0].branch===5&&clocks[1].branch===4);
 const start=ut+28800,end=29*day+ut2+28800,dur=end-start;
 const counts=count(start,dur),nominal=count(start,30*day),loss=nominal.map((v,i)=>v-counts[i]);
 ck("30 degree interval 29d10h36m09s",dur===29*day+10*3600+36*60+9&&30*day-dur===48231);
 ck("time deficit assigned by head phase, not equal",counts.reduce((s,x)=>s+x,0)===dur&&loss.join()==="32962,0,15269");
 const edge=b.cases.find(r=>r.id==="Y1-Bing-day-Gen");ck("GZ802 upstream case retained",edge.model.o===3&&edge.model.v===3&&edge.model.d===9);
 return {scope:"Conditional formal time contracts; modern UT ephemeris and conventional longitude, not Qing calendar clock. Two 30-degree endpoints enclose two 15-degree qi intervals; middle XiaoHan not observed, no individual qi duration claimed. Day index midnight and branch center at even hours; no historical day-boundary adjudication. Duration is measure, not count of discrete chart labels. Original variants are from electronic transcription, original scans of Jingyou unavailable. Nominal 15-day fold does not prove complete intercalation algorithm.",checks,sourceHeads,samples,split,bins,clocks,solar:{startUT:"1796-12-21 01:09:22",endUT:"1797-01-19 11:45:31",start,end,dur,loss,counts,nominal,thresholdLongitude:(9*3600-ut)/240},reused:{jd:a.jd,edge}};
}
const a=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ794_嘉庆甲子冬至日界与藏汉月九数多层别名实际输出_chatgpt.json","utf8"));
const b=JSON.parse(fs.readFileSync(process.argv[3]||"原始证据/GZ802_景祐三层式盘附录年代与丙寅日双盘复装及神盘反向实际输出_chatgpt.json","utf8"));
console.log(JSON.stringify(experiment(a,b),null,2));
