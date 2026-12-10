function experiment(rows){
const mod=(x,n)=>((x%n)+n)%n, ring=[..."子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬"], names=[..."甲乙丙丁戊己庚辛壬癸"], anchors=[[1,7],[0,8],[11,9],[11,9],[1,7],[0,8],[1,7],[6,2],[5,3],[5,3]];
const q=(j,a)=>mod(21+2*(j-a),24), bury=(h,j)=>mod(h-2*j,6)===1;
let candidates=[];for(let j=0;j<12;j++)for(let g=0;g<10;g++)for(let z=0;z<2;z++){let a=anchors[g][z],h=q(j,a);candidates.push({j,g:names[g],z,a,h,bury:bury(h,j)})}
const gates=[];for(const row of rows)for(let j=0;j<12;j++){let a=q(j,1),b=q(j,7);let xs=[];for(let k=0;k<4;k++){const day=h=>{let t=mod(4*h-4+k,96);return t>=24+row.x&&t<72+row.y};xs.push(Number(day(a))+Number(!day(b)))}gates.push({i:row.i,j,day:ring[a],night:ring[b],xs})}
const hist={};for(let g of gates)for(let n of g.xs)hist[n]=(hist[n]??0)+1;
const transitions=gates.filter(g=>new Set(g.xs).size>1);
let early={h:15,a:1,j:10,p:mod(15+2*(1-10),24)},later={h:3,a:7,j:10,p:mod(3+2*(7-10),24)};
const sky={computed:ring[mod(21+12,24)],early:"乙",later:"巽"};
return {n:candidates.length,both:candidates.filter(c=>c.bury).length,stems:[...new Set(candidates.filter(c=>c.bury).map(c=>c.g))],perStem:names.map(g=>[g,candidates.filter(c=>c.g===g&&c.bury).length]),candidates,gates:{n:gates.length,phases:4,hist,transitions,all:gates},early,later,sky,checks:{anchors240:candidates.length===240,intersection72:candidates.filter(c=>c.bury).length===72,onlyThree:[...new Set(candidates.filter(c=>c.bury).map(c=>c.g))].join("")==="甲戊庚",fullOpposite:mod(early.h-later.h,24)===12,anchorsBoth:early.p===21&&later.p===21,skyConflict:sky.computed!==sky.early&&sky.computed===sky.later,phaseCount:Object.values(hist).reduce((a,b)=>a+b,0)===1536,gateVaries:transitions.length>0}};
}
const rows=[{"i":1,"x":3,"y":-3},{"i":2,"x":2,"y":-2},{"i":3,"x":1,"y":-1},{"i":4,"x":0,"y":0},{"i":5,"x":0,"y":0},{"i":6,"x":0,"y":0},{"i":7,"x":-1,"y":1},{"i":8,"x":-2,"y":2},{"i":9,"x":-3,"y":3},{"i":10,"x":-4,"y":4},{"i":11,"x":-4,"y":4},{"i":12,"x":-4,"y":4},{"i":13,"x":-5,"y":5},{"i":14,"x":-4,"y":4},{"i":15,"x":-4,"y":4},{"i":16,"x":-4,"y":4},{"i":17,"x":-3,"y":3},{"i":18,"x":-2,"y":2},{"i":19,"x":-1,"y":1},{"i":20,"x":0,"y":0},{"i":21,"x":0,"y":0},{"i":22,"x":0,"y":0},{"i":23,"x":1,"y":-1},{"i":24,"x":2,"y":-2},{"i":25,"x":3,"y":-3},{"i":26,"x":4,"y":-4},{"i":27,"x":4,"y":-4},{"i":28,"x":4,"y":-4},{"i":29,"x":5,"y":-5},{"i":30,"x":4,"y":-4},{"i":31,"x":4,"y":-4},{"i":32,"x":4,"y":-4}];
console.log(JSON.stringify(experiment(rows),null,2));
