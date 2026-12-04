// GZ587 independent research, not shared CLI publication. Run from repo root: node 实验/GZ587_1135平交跨转日与正交实算_chatgpt.mjs
import {readFileSync} from 'node:fs';
import {jiyuanAnchorContract} from '../工具/研究资产_chatgpt/jiyuan_anchor_v1.mjs';
function experiment(old446,old447,old585,table,anchor){
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
const q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const g=gcd(n,d);return[n/g,d/g]};
const parse=s=>q(...s.split("/").map(BigInt)),add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),floor=a=>a[0]>=0n?a[0]/a[1]:(a[0]-a[1]+1n)/a[1],wrap=(a,b)=>sub(a,mul(q(floor(div(a,b))),b)),fmt=a=>a[0]+"/"+a[1],num=a=>Number(a[0])/Number(a[1]),out=a=>({exact:fmt(a),decimal:num(a)}),eq=(a,b)=>fmt(a)===fmt(b);
const old=old446.r.find(x=>x.cal==="纪元"&&x.y===1135),ev=old447.rows.find(x=>x.key==="J"&&x.label==="1135五月"),solar=old585.execution.result.exactRing;
const D=q(old.D),S=q(old.P),Q=mul(q(old.n),q(old.Y)),M=add(sub(Q,q(old.run)),mul(q(ev.i),S)),J=parse("198377088/1000"),T=parse("200873099/1000"),C=parse(solar.cycle),W=parse(solar.winterAnchor),v=q(72900,5453),m=q(534751,40000);
const R=wrap(M,J),delta=sub(J,R),d=div(delta,D),A=div(sub(M,Q),D),E=add(M,delta),night=sub(E,wrap(E,D)),nightTurn=wrap(night,T),eventTurn=wrap(E,T),day=x=>Number(floor(div(x,D)))+1,rem=x=>wrap(x,D),qCivil=rem(E);
const row21=table.rows[20],row22=table.rows[21],sp=table.constants.special.find(x=>x.day===21);
if(day(nightTurn)!==21||day(eventTurn)!==22||row21[5][0]!==38||row21[5][1]!==-16||row22[5]!==-120)throw Error("wrong source address");
const x=sub(add(rem(nightTurn),qCivil),q(sp.initial));
const fixed=add(sub(q(row21[6]),q(row21[5][0])),div(mul(q(-row21[5][1]),x),q(sp.tail)));
const relocated=add(q(row22[6]),div(mul(q(-row22[5]),rem(eventTurn)),D));
const meanJDN=old.winterJDN+Number(floor(div(M,D))-floor(div(Q,D)));
const result=[["fixed_row21_tail_extrapolation",fixed],["event_row22_readdress",relocated]].map(([name,P])=>{
 const result=anchor({frame:"jiyuan.S79.L477_L482.same_epoch_ancient_degrees",d:fmt(d),A:fmt(A),W:fmt(W),P:fmt(P)});
 const corrected=sub(E,P),correctedTurn=wrap(corrected,T),L=parse(result.initialAncientLongitude);
 if(day(correctedTurn)!==22)throw Error("speed address changed beyond implemented domain");
 const angle=(r)=>add(q(row22[4],100),div(mul(q(-row22[3],100),r),D));
 const fast=wrap(add(add(W,A),add(mul(m,div(sub(corrected,M),D)),angle(rem(correctedTurn)))),C);
 const same=wrap(add(add(W,A),add(mul(m,div(sub(corrected,M),D)),angle(rem(eventTurn)))),C);
 const edges=solar.hostEdges.map(parse),idx=edges.findIndex((x,i)=>i<edges.length-1&&num(L)>=num(x)&&num(L)<num(edges[i+1]));
 const lodges="斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕".split(" ");
 return {name,P:out(P),correctedJDN:meanJDN+Number(floor(div(corrected,D))-floor(div(M,D))),correctedHour:24*num(div(rem(corrected),D)),correctedTurnRow:day(correctedTurn),correctedTurnRemainder:out(rem(correctedTurn)),L:out(L),lodge:lodges[idx],within:out(sub(L,edges[idx])),nextL:out(parse(result.nextAncientLongitude)),speedAngle:out(fast),speedMinusAnchor:out(sub(fast,L)),mixedTimeSpeedMinusAnchor:out(sub(same,L))};
});
const priorQ=old.months[0],checks={meanRemainder:eq(rem(M),q(ev.r)),meanTurnMatches:Math.abs(num(div(wrap(M,T),D))-ev.tr)<1e-12,meanQiMatches:Math.abs(num(A)-ev.qi)<1e-12,meanAddressMatches:meanJDN===priorQ.jdn+207,periodRemainderZero:eq(wrap(E,J),q(0)),nightToEventTurn:eq(wrap(add(nightTurn,qCivil),T),eventTurn),sameAngle:result[0].L.exact===result[1].L.exact,correctionDifferenceNonzero:!eq(fixed,relocated),bothCrossCivilDay:result.every(a=>a.correctedJDN===meanJDN+2),row21EndMatchesRow22:eq(add(sub(q(row21[6]),q(row21[5][0])),q(-row21[5][1])),q(row22[6]))};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return {scope:"E1 conditional continuous historical date; E2 electronic sources, not native integer, not independent observation",meanJDN,meanIntegral:out(M),meanRemainder:out(rem(M)),R:out(R),distanceDays:out(d),A:out(A),W:out(W),flatJDN:meanJDN+Number(floor(div(E,D))-floor(div(M,D))),flatHour:24*num(div(qCivil,D)),flatRemainder:out(qCivil),nightTurnRow:day(nightTurn),nightTurnRemainder:out(rem(nightTurn)),eventTurnRow:day(eventTurn),eventTurnRemainder:out(rem(eventTurn)),fixedOverrun:out(sub(x,q(sp.tail))),PfixedMinusReaddress:out(sub(fixed,relocated)),correctedTimeDifferenceSeconds:out(mul(div(sub(relocated,fixed),D),q(86400))),result,checks};
}
const paths=["实验/GZ446_经朔整数与朏朒代理实际输出_chatgpt.json","实验/GZ447_逐日率进朔与赤黄宫界实际输出_chatgpt.json","工具/研究资产_chatgpt/publications/historical-civil-slice-20261204/report.json","原始证据/GZ583_纪元月离二十八行电子原表结构化_chatgpt.json"];
console.log(JSON.stringify(experiment(...paths.map(p=>JSON.parse(readFileSync(p,'utf8'))),jiyuanAnchorContract),null,2));
