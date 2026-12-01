function run(){
const mod=(x,n=12)=>(x%n+n)%n,B=[..."子丑寅卯辰巳午未申酉戌亥"],J=[..."建除满平定执破危成收开闭"],H="司命 勾陈 青龙 明堂 天刑 朱雀 金匮 天德 白虎 玉堂 天牢 玄武".split(" "),M="神后 大吉 功曹 太冲 天罡 太一 胜光 小吉 传送 从魁 天魁 徵明".split(" ");
const examples=[[2,"青龙 明堂 天刑 朱雀 金匮 天德 白虎 玉堂 天牢 玄武 司命 勾陈"],[8,"青龙 明堂 天刑 朱雀 金匮 天德 白虎 玉堂 天牢 玄武 司命 勾陈"],[3,H.join(" ")],[9,H.join(" ")],[6,"金匮 天德 白虎 玉堂 天牢 玄武 司命 勾陈 青龙 明堂 天刑 朱雀"],[0,"金匮 天德 白虎 玉堂 天牢 玄武 司命 勾陈 青龙 明堂 天刑 朱雀"]].map(([b,s])=>({b,obs:s.split(" "),pred:B.map((_,d)=>H[mod(d-2*b+6)])}));
const anchor=B.map((b,i)=>({b,build:i,y:mod(-i),G:mod(6-i),K:mod(-i),shift:mod(2*i-6),qing:mod(2*i-4),flat:mod(i+3),receive:mod(i-3),tangG:mod(i+3*(i%2===0?1:-1)),tangK:mod(i-3*(i%2===0?1:-1))}));
const train="白虎 天牢 勾陈 司命 青龙 朱雀 明堂 天刑 金匮 天德 玉堂 玄武".split(" ");
const raw=[
["P2632v","宫",0,"白虎 天牢 勾陈 司命 青龙 朱雀 明堂 天刑 金匮 天德 玉堂 玄武"],
["P2632v","商",2,"玉堂 玄武 白虎 天牢 勾陈 司命 青龙 朱雀 明堂 天刑 青龙 天德"],
["P2632v","徵",6,"明堂 天刑 金匮 天德 玉堂 玄武 白虎 天牢 勾陈 司命 青龙 朱雀"],
["P2632v","羽",4,"金匮 天德 玉堂 玄武 白虎 天牢 勾陈 司命 青龙 朱雀 明堂 天刑"],
["P2962v","角",2,"玉堂 玄武 白虎 天牢 勾陈 司命 青龙 朱雀 明堂 天刑 金匮 天德"],
["P2615","宫",0,"白虎 天牢 - - - - - 天刑 金匮 天德 玉堂 -"],
["P2615","商",2,"玉堂 玄武 白虎 天牢 勾陈 司命 青龙 朱雀 - - - -"],
["P2615","角",2,"玉堂 玄武 白虎 天牢 - - - - - - - -"],
["P2615","徵",6,"明堂 天刑 金匮 天德 玉堂 玄武 月□ 天空 勾陈 司命 青龙 朱雀"],
["P2615","羽",4,"金匮 天德 玉堂 玄武 白虎 天牢 勾陈 司命 青龙 朱雀 明堂 天刑"],
["P2615","合图",0,"白虎 天牢 勾陈 司命 青龙 朱雀 明堂 天刑 - - - 玄武"]];
const best=(ring,obs)=>{let r=[];for(let e of [1,-1])for(let k=0;k<12;k++)r.push({e,k,hit:obs.filter((x,d)=>x!=="-"&&x===ring[mod(e*d+k)]).length});return r.sort((a,b)=>b.hit-a.hit)};
const houses=raw.map(([ms,s,a,t])=>{let obs=t.split(" "),pred=B.map((_,d)=>train[mod(d-a)]);return {ms,s,a,obs,pred,n:obs.filter(x=>x!=="-").length,hit:obs.filter((x,d)=>x===pred[d]).length,bestQ:best(H,obs)[0],bestHouse:best(train,obs)[0],mismatch:obs.map((x,d)=>({d,x,p:pred[d]})).filter(x=>x.x!=="-"&&x.x!==x.p)}});
const aset={宫:0,商:9,角:3,徵:6,羽:0};
const houseJ=[
["P2615","宫","成 收 - - - 除 满 平 定 执 破 危","胜光 小吉 - - - 徵明 神后 大吉 功曹 太冲 天罡 太一"],
["P2615","商","闭 建 除 满 平 定 执 破 危 成 收 开","从魁 天魁 - 徵明 大吉 功曹 太冲 天罡 太一 胜光 小吉 传送"],
["P2615","角","执 破 危 成 收 开 闭 建 除 满 平 定","太冲 天罡 太一 胜光 小吉 传送 从魁 天魁 徵明 神后 大吉 功曹"],
["P2615","徵","满 平 定 执 破 危 成 收 开 闭 建 除","神后 大吉 功曹 太冲 天罡 太一 胜光 小吉 - - - 徵明"],
["P2615","羽","成 收 开 闭 建 除 满 平 定 执 破 危","胜光 小吉 传送 从魁 天魁 徵明 神后 大吉 功曹 太冲 天罡 太一"],
["P2632v","宫","成 收 开 闭 建 除 满 平 定 执 破 危","真光 小吉 传定 从魁 天罡 徵明 神后 大吉 功曹 冲 魁 太一"],
["P2632v","商","闭 建 除 满 平 定 执 破 危 成 收 开","从魁 天罡 出明 - 大吉 功曹 太冲 天剋 太一 光仙 小吉 传送"],
["P2632v","羽","收 收 开 闭 建 除 满 - 定 执 破 危","昇光 小吉 送 从魁 天魁 徵明 辰后 大吉 功曹 太冲 天罡 太一"],
["P2962v","角","开 闭 建 成 收 定 执 破 - - - 定","传送 - - 昇光 小吉 功曹 太冲 天罡 - - - 功曹"],
["P2962v","徵","满 平 定 - - - - 收 - - - -","神后 大吉 功曹 太冲 - - - 小吉 - - - 徵明"]];
const rows=houseJ.map(([ms,s,j,m])=>{let a=aset[s],js=j.split(" "),msx=m.split(" "),jp=B.map((_,d)=>J[mod(d-a+8)]),mp=B.map((_,d)=>M[mod(d-a+6)]);return {ms,s,a,js,msx,jp,mp,jn:js.filter(x=>x!=="-").length,jh:js.filter((x,d)=>x===jp[d]).length,mn:msx.filter(x=>x!=="-").length,mh:msx.filter((x,d)=>x===mp[d]).length,pairs:js.flatMap((x,d)=>x!=="-"&&msx[d]!=="-"?[{j:x,m:msx[d],pred:M[mod(J.indexOf(x)-2)],hit:msx[d]===M[mod(J.indexOf(x)-2)]}]:[])}});
const aggregate=a=>({n:a.reduce((s,x)=>s+x.n,0),hit:a.reduce((s,x)=>s+x.hit,0)}),pairs=rows.flatMap(x=>x.pairs),sky=H.map((x,i)=>({x,i,house:train.indexOf(x)}));
return {examples,anchor,train,houses,rows,sky,stats:{examples:examples.reduce((s,x)=>s+x.obs.filter((v,i)=>v===x.pred[i]).length,0),rotations:new Set(anchor.map(x=>x.shift)).size,phaseSame:anchor.filter(x=>x.G===x.tangG).length,pairsUnordered:anchor.filter(x=>[x.flat,x.receive].includes(x.G)).length,tangFixed:anchor.filter(x=>x.tangG===x.flat).length,house:aggregate(houses.slice(1)),qBest:houses.slice(1).reduce((s,x)=>s+x.bestQ.hit,0),fullBestQ:best(H,train)[0],jTotal:rows.reduce((s,x)=>s+x.jn,0),jHit:rows.reduce((s,x)=>s+x.jh,0),mTotal:rows.reduce((s,x)=>s+x.mn,0),mHit:rows.reduce((s,x)=>s+x.mh,0),pairN:pairs.length,pairHit:pairs.filter(x=>x.hit).length}};
}
console.log(JSON.stringify(run(),null,2));
