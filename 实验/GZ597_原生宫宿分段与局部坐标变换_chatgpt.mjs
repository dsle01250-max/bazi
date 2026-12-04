// GZ597 direct research, run at repository root
import {readFileSync} from 'node:fs';
function research(old,season){
if(old.pairs.length!==3||season.runs.A.length!==16||season.runs.B.length!==8)throw Error("source");
const cuts=[
{l:"尾",before:"卯",after:"寅",beforeEnd:2,afterStart:3,source:"A177/176 C195/193"},
{l:"斗",before:"寅",after:"丑",beforeEnd:3,afterStart:4,source:"C193/191 A175; poem125 inconsistent wording"},
{l:"氐",before:"辰",after:"卯",beforeEnd:1,afterStart:2,source:"A178/177; C195 also says 氐一, C197 says 氐一在辰",conflict:true},
{l:"张",before:"午",after:"巳",beforeEnd:14,afterStart:15,source:"A180/179 C201/199"},
{l:"井",before:"申",after:"未",beforeEnd:8,afterStart:9,source:"A182/181 C205/203"},
{l:"柳",before:"未",after:"午",beforeEnd:3,afterStart:4,source:"A181/180; C203 only 初至二, C201 四至八",Cgap:true},
{l:"毕",before:"酉",after:"申",beforeEnd:6,afterStart:7,source:"A183/182 C207/205; A半 meaning not fractional boundary"},
{l:"轸",before:"巳",after:"辰",beforeEnd:9,afterStart:10,source:"A179/178 C199/197; A starts 巳轸二"},
{l:"危",before:"子",after:"亥",beforeEnd:12,afterStart:13,source:"A174/185 C188/210; C189 also 危八至十三月"},
{l:"奎",before:"亥",after:"戌",beforeEnd:1,afterStart:2,source:"A185/184 C208"}];
const seq=(a,b,f)=>Array.from({length:b-a+1},(_,i)=>({d:a+i,v:f(a+i)}));
const countRuns=a=>a.reduce((n,x,i)=>n+(i===0||x.v!==a[i-1].v?1:0),0);
const compare=(name,a,b)=>{if(a.length!==b.length||a.some((x,i)=>x.d!==b[i].d))throw Error("domain");return {name,a,b,n:a.length,equal:a.filter((x,i)=>x.v===b[i].v).length,runsA:countRuns(a),runsB:countRuns(b),countsA:Object.fromEntries([...new Set(a.map(x=>x.v))].map(v=>[v,a.filter(x=>x.v===v).length])),countsB:Object.fromEntries([...new Set(b.map(x=>x.v))].map(v=>[v,b.filter(x=>x.v===v).length]))}};
const D=compare("丑斗 非春 非甲乙",seq(4,22,d=>d<=9?"木":"土"),seq(4,22,d=>d<=13?"木":"土"));
const T=compare("寅尾 非丙丁，六七读到七候选",seq(3,16,d=>"木"),seq(3,16,d=>d<=7?"火":"木"));
const Tstrict=compare("寅尾 六度确定早段，七度不明剔除",T.a.filter(x=>x.d!==7),T.b.filter(x=>x.d!==7));
const J=compare("未井九至十五",seq(9,15,d=>"木"),seq(9,15,d=>"木"));
const W=compare("巳翼夏与秋冬",seq(1,19,d=>"火"),seq(1,19,d=>"水"));
const Q=compare("申井五至八甲乙与其他",seq(5,8,d=>"木"),seq(5,8,d=>"水"));
const BI=compare("申毕七至十四昼夜",seq(7,14,d=>"水"),seq(7,14,d=>"月"));
const Dshift=[];for(let k=-18;k<=18;k++){const both=D.a.filter(x=>D.b.some(y=>y.d===x.d+k));Dshift.push({k,overlap:both.length,matches:both.filter(x=>D.b.find(y=>y.d===x.d+k).v===x.v).length})}
const warp={scope:"continuous ordinal-cell proxy only; not original fractional endpoints",A:[4,10,23],C:[4,14,23],slopes:["5/3","9/13"],checks:[]};const f=x=>x<=10?4+(x-4)*5/3:14+(x-10)*9/13;warp.checks=[4,10,23].map((x,i)=>({x,mapped:f(x),target:warp.C[i],ok:Math.abs(f(x)-warp.C[i])<1e-12}));
if(D.equal!==15||T.equal!==9||Tstrict.equal!==9||J.equal!==7||Dshift.find(x=>x.k===4).matches!==15||Dshift.find(x=>x.k===4).overlap!==15||!warp.checks.every(x=>x.ok))throw Error("result");
return {scope:"E1 integer degree address probes from Xing Xue Da Cheng v5 received text. No global historical widths or physical ecliptic conversion. A/C chapters may have different output roles. Degree ranges inclusive ordinal cells, not observed precise continuous bounds.",cuts,rows:[D,T,Tstrict,J,W,Q,BI],Dshift,warp,dayTemplates:season.quarters.map(q=>({season:q.season,segments:q.segments})),oldCounterexamples:old.pairs,conclusion:{sameStructurePossible:["丑斗 ordered 木土 split: local monotone piecewise reparametrization can align; not a common physical coordinate solution"],differentStructure:["寅尾 A constant C two runs, no onto continuous bijection plus label bijection","巳翼/申井/申毕 fixed address entire intervals switch with context"],missing:"Full same-edition host widths, precise palace boundary, epoch, solar-vs-ASC mapping and historical transmission. No global fit."}};
}
const paths=["原始证据/GZ595_宫宿度条件取用实际输出_chatgpt.json","原始证据/GZ596_司令分段与坐标变换实际输出_chatgpt.json"];
console.log(JSON.stringify(research(...paths.map(p=>JSON.parse(readFileSync(p,'utf8')))),null,2));
