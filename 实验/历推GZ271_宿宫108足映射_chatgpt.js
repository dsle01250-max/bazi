function experiment(){
 const h="婁 胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫 角 亢 氐 房 心 尾 箕 斗 女 虛 危 室 壁 奎".split(" ");
 const signs="羊 牛 婬 蟹 獅 女 秤 蠍 弓 磨 瓶 魚".split(" ");
 const raw=["婁4 胃4 昴1","昴3 畢4 觜2","觜2 參4 井3","井1 鬼4 柳4","星4 張4 翼1","翼3 軫4 角2","角2 亢4 氐3","氐1 房4 心4","尾4 箕4 斗1","斗3 女4 虛2","虛2 危4 室3","室1 壁4 奎4"];
 const text=raw.map(r=>r.split(" ").flatMap(t=>Array(Number(t.slice(-1))).fill(t.slice(0,-1))));
 const mat=h.map((x,i)=>({host:x,signs:[...new Set(Array.from({length:4},(_,j)=>signs[Math.floor((4*i+j)/9)]))]}));
 let same=0;for(let i=0;i<108;i++){if(text[Math.floor(i/9)][i%9]===h[Math.floor(i/4)])same++;}
 const split=mat.filter(x=>x.signs.length===2).map(x=>x.host);
 const result={feet:same,hosts:h.length,signs:signs.length,unambiguous:27-split.length,split,edges:mat.reduce((a,v)=>a+v.signs.length,0),wei:mat.find(x=>x.host==="尾"),ordinalBoundary:6,coordinateBoundaryCandidates:[5,6],ancientWeiDegree:4.93,deficits:[5-4.93,6-4.93]};
 if(same!==108||split.length!==9||result.edges!==36||result.wei.signs[0]!=="弓")throw Error("regression");return result;
}
console.log(JSON.stringify(experiment(),null,2));
