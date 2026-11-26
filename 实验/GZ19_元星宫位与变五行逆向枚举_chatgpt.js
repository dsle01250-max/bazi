// GZ19: independent transcriptions of palace chart and directed change-element graph.
const A="火孛木金土月水炁计罗",S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥";
const stemPal=[2,11,3,10,1,0,4,9,5,8],palStars="月土火木水计日月罗炁金孛",lord="土土木火金水日月水金火木";
const gen=[...S].map((s,i)=>palStars[stemPal[i]]).join("");
const g={水:"计罗",火:"木金",木:"土月",金:"月土",土:"水炁",计:"火孛",罗:"孛火",炁:"罗计",孛:"金木",月:"炁水"},k={水:"火孛",火:"土月",木:"水炁",金:"炁水",土:"计罗",计:"木金",罗:"金木",炁:"孛火",孛:"月土",月:"罗计"};
const groups={};for(const p of Object.keys(g)){const key=[...g[p]].sort().join("");(groups[key]??=[]).push(p)}
const G=Object.values(groups).map(a=>a.sort().join(""));const idx=p=>G.findIndex(a=>a.includes(p)),next=G.map(a=>idx(g[a[0]][0]));
const candidates=[];for(let i=0;i<5;i++){let a=[i];for(let j=1;j<5;j++)a.push(next[a.at(-1)]);for(let m=0;m<32;m++)candidates.push(a.map((v,j)=>m>>j&1?[...G[v]].reverse().join(""):G[v]).join(""))}
const pred=(p,c,n)=>{const j=(Math.floor(c.indexOf(p)/2)+n)%5*2;return c.slice(j,j+2)};
const good=(c,h,n)=>Object.keys(h).reduce((t,p)=>t+[...h[p]].filter(q=>pred(p,c,n).includes(q)).length,0);
console.log(JSON.stringify({gen,match:[...A].filter((v,i)=>gen[i]===v).length,stemPal:stemPal.map(i=>B[i]),pair:[0,2,4,6,8].map(i=>(stemPal[i]+stemPal[i+1])%12),sameLords:[...B].filter((b,i)=>palStars[i]===lord[i]),nodeSeparation:Math.abs(palStars.indexOf("罗")-palStars.indexOf("计")),groups:G,genEdges:good(A,g,1),controlEdges:good(A,k,2),candidates:candidates.length,distinct:new Set(candidates).size,both:candidates.filter(c=>good(c,g,1)===20&&good(c,k,2)===20).length,anchor:candidates.filter(c=>c[0]==="火").length,fiveAnchors:candidates.filter(c=>[0,2,4,6,8].every(i=>c[i]===A[i])).length},null,2));
