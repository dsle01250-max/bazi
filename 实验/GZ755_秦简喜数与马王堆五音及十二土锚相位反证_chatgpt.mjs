import {readFileSync} from "node:fs";
function run(a,h){
const mod=(x,n)=>(x%n+n)%n,checks=[],ok=(n,b)=>{if(!b)throw Error(n);checks.push(n)};
const qin=[
["金",9,"辛亥 辛巳 甲子 乙丑 乙未 壬申 壬寅 癸卯 庚戌 庚辰"],
["水",5,"癸亥 癸巳 丙子 丙午 丁丑 丁未 乙酉 乙卯 甲寅 甲申 壬戌 壬辰"],
["木",7,"己亥 己巳 癸丑 癸未 庚申 庚寅 辛酉 辛卯 戊戌 戊辰 壬午"],
["火",3,"丙寅 丙申 丁酉 丁卯 甲戌 甲辰 乙亥 乙巳 戊午 己丑 己未"],
["土",2,"戊申 戊寅 己酉 己卯 丙戌 丙辰 丁亥 丁巳 庚子 庚午 辛丑 辛未"]];
const ma=[
["土",2,"戊寅申 己卯酉 丙辰戌 丁巳亥 庚子午 辛丑未"],
["木",7,"己巳亥 庚寅申 辛卯酉 戊辰戌 壬子午 癸丑未"],
["火",3,"丙寅申 丁卯酉 甲辰戌 乙巳亥 戊子午 己丑未"],
["水",5,"癸巳亥 丙子午 丁丑未 乙酉卯 甲寅申 壬辰戌"],
["金",9,"辛巳亥 壬寅申 甲子午 乙丑未 癸卯酉 庚辰戌"]];
const by=Object.fromEntries(a.out.map(x=>[x.pillar,x]));
const expand=s=>s.split(" ").flatMap(x=>[...x.slice(1)].map(b=>x[0]+b));
const parse=(t,expandFn)=>t.flatMap(([e,n,s])=>expandFn(s).map(p=>({p,e,n,expected:by[p]?.computed,song:by[p]?.n,match:by[p]?.computed===e})));
const Q=parse(qin,s=>s.split(" ")),M=parse(ma,expand);
ok("Qin preserved 56",Q.length===56&&new Set(Q.map(x=>x.p)).size===56&&Q.every(x=>x.match));
ok("Mawangdui all 60",M.length===60&&new Set(M.map(x=>x.p)).size===60&&M.every(x=>x.match));
const missing=a.out.filter(x=>!Q.some(y=>y.p===x.pillar)).map(x=>x.pillar);
ok("four omissions",missing.slice().sort().join()===["甲午","癸酉","壬子","戊子"].sort().join());
const score=t=>t.filter(x=>x.n===x.song).length;
ok("raw codes only two classes",score(Q)===23&&score(M)===24);
const affine=[];for(let k=0;k<10;k++)for(let b=0;b<10;b++)affine.push({k,b,hits:M.filter(x=>mod(k*x.song+b,10)===x.n).length});
ok("no affine conversion",affine.every(x=>x.hits<60));
const anchor=a.anchors.map(x=>({...x,stage:["旺","墓","生"][x.branch%3],pair:Math.floor(x.stem/2),opposite:a.anchors[(x.branch+6)%12].pillar}));
const matrix=[2,3,1].map(g=>["生","旺","墓"].map(s=>anchor.filter(x=>x.pair===g&&x.stage===s).length));
ok("all stages four anchors",["生","旺","墓"].every(s=>anchor.filter(x=>x.stage===s).length===4));
const ph=Array.from({length:60},(_,p)=>{let n=0,seasonHit=0,humanHit=0,per=[0,0,0,0];for(const r of h.rows){if(a.out[mod(r.i+p,60)].computed==="土"){n++;if(r.d>=72){seasonHit++;per[r.q]++}if(r.human==="土")humanHit++}}return{p,n,seasonHit,humanHit,per}});
ok("annual equal budget not equality",ph.every(x=>x.n===72&&x.seasonHit<72&&x.humanHit<72));
return {scope:"Qin A second Yu Xuyu manuscript transcription in Wang Qiang 2018 and Jao photo; four omissions not treated as data. Mawangdui travel text through Wang's transcription, earth joy 2 editorial restoration. Compare frozen GZ754 without recomputing. Affine map mod10 diagnostic only. Nominal 360-day phase comparison not real calendar dates. Anchor role defined by branch mod3, not proof of historical interpretation.",checks,Q,M,missing,scores:{qin:score(Q),ma:score(M)},affine,anchor,matrix,ph};
}
const read=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(run(...["原始证据/GZ754_翼玄隔八纳音与十二土锚顺数停止原术复原实际输出_chatgpt.json","原始证据/GZ634_四土生命周期与主客门控实际输出_chatgpt.json"].map(read)),null,2));
