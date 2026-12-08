import fs from 'node:fs';
// Usage: node <script> <GZ614 output> <GZ924 output> <GZ910 output>
function run(n,old,oldRing){
 const B="子丑寅卯辰巳午未申酉戌亥",G="甲乙丙丁戊己庚辛壬癸",E="木火土金水",core="水土木木土火火土金金土水",mod=(a,n)=>(a%n+n)%n;
 const N=new Map(n.sex.map(x=>[x.pillar,x.element])),stem=p=>E[Math.floor(G.indexOf(p[0])/2)],branch=p=>core[B.indexOf(p[1])],rel=(a,b)=>["同","生","克","被克","被生"][mod(E.indexOf(b)-E.indexOf(a),5)];
 const gods=["天后","天乙","青龙","六合","勾陈","螣蛇","朱雀","太常","白虎","太阴","天空","玄武"];
 const native=["壬子","己丑","甲寅","乙卯","戊辰","丁巳","丙午","己未","庚申","辛酉","戊戌","癸亥"];
 const shending=[["天乙","己丑"],["螣蛇","丁巳"],["朱雀","丙午"],["六合","乙卯"],["勾陈","戊辰"],["青龙","甲寅"],["天后","壬子"],["太阴","辛酉"],["玄武","癸亥"],["太常","己未"],["白虎","庚申"],["天空","戊戌"]];
 const d=new Map(shending),rows=native.map((p,i)=>{const predicted=G[2*E.indexOf(core[i])+i%2]+B[i];return {p,g:gods[i],shending:d.get(gods[i]),predicted,stem:stem(p),branch:branch(p),nayin:N.get(p)}});
 const normalLu="寅卯巳午巳午申酉亥子",jigong="寅辰巳未巳未申戌亥丑";
 const regular=["天乙","螣蛇","朱雀","六合","勾陈","青龙","天空","白虎","太常","玄武","太阴","天后"];
 const layouts=[];for(let a=0;a<12;a++)for(let dir of [1,-1]){let match=gods.filter((g,i)=>g===regular[mod(dir*(i-a),12)]).length;layouts.push({a:B[a],dir,match});}
 const best=Math.max(...layouts.map(x=>x.match)),hist={};for(let x of layouts)hist[x.match]=(hist[x.match]||0)+1;
 const later=gods.slice();[later[0],later[11]]=[later[11],later[0]];
 const affine=[];for(let a of [1,5,7,11])for(let c=0;c<12;c++)affine.push({a,c,match:gods.filter((g,i)=>g===later[mod(a*i+c,12)]).length});
 const pairs=[["丙午","壬子","不破"],["丁巳","癸亥","不冲"],["壬子","丙午","未济"],["癸亥","丁巳","未济"],["丁巳","壬子","较佳"],["丙午","癸亥","较佳"],["甲寅","庚申","不刑"],["乙卯","辛酉","不鬼"],["庚申","乙卯","不元辰"],["辛酉","甲寅","不元辰"],["戊辰","戊戌","不返吟不冲"]].map(([p,q,label])=>({p,q,label,positive:[stem(p),stem(q)],nayin:[N.get(p),N.get(q)],positiveRelation:rel(stem(p),stem(q)),nayinRelation:rel(N.get(p),N.get(q)),clash:mod(B.indexOf(p[1])-B.indexOf(q[1]),12)===6,stemCombine:mod(G.indexOf(p[0])-G.indexOf(q[0]),10)===5,paritySame:G.indexOf(p[0])%2===G.indexOf(q[0])%2}));
 const oldPair=old.waterFire[0];
 const metrics={sameHome:rows.filter(x=>x.p===x.shending).length,generated:rows.filter(x=>x.predicted===x.p).length,nayinSame:rows.filter(x=>x.nayin===x.stem).length,ordinaryLu:rows.filter(x=>normalLu[G.indexOf(x.p[0])]===x.p[1]).length,jigong:rows.filter(x=>jigong[G.indexOf(x.p[0])]===x.p[1]).length,bestDynamic:best,modernSwap:gods.filter((g,i)=>g===later[i]).length,affineBest:Math.max(...affine.map(x=>x.match))};
 const assertions=[];const check=(k,v)=>{if(!v)throw Error(k);assertions.push(k)};
 check("home12",metrics.sameHome===12);check("branchParityGenerates",metrics.generated===12);check("core12",rows.every(x=>x.stem===x.branch));check("bijective",new Set(rows.map(x=>x.g)).size===12);
 check("notOrdinaryLu",metrics.ordinaryLu===4);check("notJigong",metrics.jigong===3);check("notDynamic",best<12);check("laterSwap10",metrics.modernSwap===10);check("swapNotAffine",metrics.affineBest<12);check("waterFireOrder",pairs[0].clash&&pairs[2].clash&&pairs[0].label!==pairs[2].label);check("sameParityClash",pairs.slice(0,4).every(x=>x.clash&&x.paritySame));check("preferredCrossParity",pairs.slice(4,6).every(x=>!x.clash&&!x.paritySame));check("preferredNotAlwaysStemCombine",pairs.slice(4,6).filter(x=>x.stemCombine).length===1);check("oldWuZiNotHome",!native.includes(oldPair.p)&&native.includes(oldPair.q));check("oldRingReuse",oldRing.sums.ground===9);
 return {scope:"Source-specific static home table versus ordinary dynamic ring; 24 abstract rings (not all physical charts), 48 invertible affine maps. Branch parity construction is a compact description, not a claimed source generator. Textual pair examples are not validated outcomes.",rows,metrics,layouts,hist,affine,pairs,oldPair,assertions};
}
console.log(JSON.stringify(run(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
