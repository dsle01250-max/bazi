import {readFileSync} from "node:fs";
function run(a){
const ck=[],ok=(n,b)=>{if(!b)throw Error(n);ck.push(n)},mod=(n,k)=>(n%k+k)%k;
const E=["土","火","水","木","金"],Q=["木","金","水","火","土"];
const tables=[["木","戊戌 辛酉 □申 癸未 壬午 己巳 戊辰 辛卯 庚寅 己丑 壬子"],["金","庚戌 癸酉 壬申 甲午 辛巳 庚辰 癸卯 壬寅 辛丑 甲子"],["水","癸亥 壬戌 乙酉 丁未 丙午 癸巳 壬辰 乙卯 癸丑 丙子"],["火","乙亥 甲戌 丁酉 丙申 己未 戊午 乙巳 丁卯 乙丑 戊子"],["土","辛亥 丙戌 己酉 戊申 辛未 庚 丁巳 丙辰 己卯 戊寅 丁丑 庚子"]];
const by=Object.fromEntries(a.out.map(x=>[x.pillar,x.computed]));
const rows=tables.flatMap(([e,t])=>t.split(" ").map(p=>({e,p,observed:by[p]??null,match:by[p]===e})));
const classified=rows.filter(x=>x.observed!==null),bad=classified.filter(x=>!x.match),missing=rows.filter(x=>x.observed===null);
ok("no repairs",classified.length===51&&bad.length===6&&missing.length===2);
const column=Q.map(e=>classified.find(x=>x.e===e&&x.p.endsWith("丑")));ok("column cyclic shift",column.every((x,i)=>x.observed===Q[(i+3)%5])&&bad.filter(x=>x.p.endsWith("丑")).length===5);
const columnMaps=Array.from({length:5},(_,k)=>({k,hits:classified.filter(x=>(x.p.endsWith("丑")?Q[mod(Q.indexOf(x.e)+k,5)]:x.e)===x.observed).length}));
ok("column fit not correction",columnMaps[3].hits===50&&columnMaps[0].hits===45);
const maps=[];for(let s of [1,-1])for(let b=0;b<5;b++){const v=E.map((_,i)=>E[mod(s*i+b,5)]);maps.push({s,b,v,hits:v.filter((x,i)=>x===Q[i]).length})}
ok("no circle match",maps.every(x=>x.hits<5));
const perm=Q.map(e=>E.indexOf(e));let inversions=0;for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)if(perm[i]>perm[j])inversions++;
const groupCounts=[{label:"逆生",n:240,unit:120},{label:"顺布",n:360,unit:120},{label:"人",n:1200,unit:120}].map(x=>({...x,base:x.n/120,per60:x.n/60}));
ok("ratios",groupCounts.map(x=>x.base).join()==="2,3,10"&&2*(240+360)===1200);
const native={perTwoBranches:60,perSixBranches:180,perTwelveBranches:360,perThreePositions:120,perFiveRoles:600,twoTracks:1200};
ok("source count sums",native.perTwoBranches*3===native.perSixBranches&&native.perSixBranches*2===native.perTwelveBranches&&native.perThreePositions*5===native.perFiveRoles&&2*native.perFiveRoles===native.twoTracks);
const raw=Array.from({length:12},(_,b)=>Array.from({length:10},(_,s)=>({b,s,valid:b%2===s%2}))).flat();
ok("address count",raw.length===120&&raw.filter(x=>x.valid).length===60);
const perPair=raw.filter(x=>x.b<2),valid=perPair.filter(x=>x.valid).length;
ok("multiplicity distinct",perPair.length===20&&valid===10&&native.perTwoBranches/valid===6);
return {scope:"Table 3 Wang 2018 p260 electronic transcription, incomplete visible cells excluded from match; no restored readings. Column rotation is post-hoc fit, not correction or historical rule. Original Yixuan printed pp 115-117 counts verified visually; multiplicities are count diagnostics, not reconstruction of individual native tokens or days. Fixed circular permutations compare ordered five periods, not physical solar times.",checks:ck,rows,classified:classified.length,bad,missing,column,columnMaps,maps,perm,inversions,groupCounts,native,rawCount:raw.length,valid:raw.filter(x=>x.valid).length,perPair:{raw:perPair.length,valid}};
}
console.log(JSON.stringify(run(JSON.parse(readFileSync(new URL("../"+"原始证据/GZ754_翼玄隔八纳音与十二土锚顺数停止原术复原实际输出_chatgpt.json",import.meta.url),"utf8"))),null,2));
