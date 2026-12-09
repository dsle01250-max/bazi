// GZ1023; frozen GZ556 blob e052f38a2a50ae36eb180c8c2b06108ca03f8440
function run(H,tab,full,pal){
const mod=(x,n)=>((x%n)+n)%n,J=H.filter(x=>x!=="牛"),feet=pal.flatMap(([p,hs])=>hs.flatMap(([h,n])=>Array.from({length:n},()=>({h,p}))));
const opts={}; for(const {h,p} of feet)(opts[h]??=new Set()).add(p);
const rows=[];for(let m=0;m<12;m++)for(let d=1;d<=30;d++){const h=tab[d-1][m],j=J[mod(J.indexOf(full[m])+d-15,27)];rows.push({m:m+1,d,h,j,possiblePalaces:[...opts[j]],HdirectPalaces:[...(opts[h]??[])]});}
function fiber(key,output){let a=new Map();for(const r of rows){let k=key(r);if(!a.has(k))a.set(k,new Set());for(const x of output(r))a.get(k).add(x);}let hist={};for(const v of a.values())hist[v.size]=(hist[v.size]??0)+1;return {keys:a.size,hist,max:Math.max(...Array.from(a.values(),v=>v.size)),ambiguous:[...a].filter(([k,v])=>v.size>1).map(([k,v])=>({key:k,values:[...v]}))};}
const keys=[["H28",r=>r.h],["month+H28",r=>r.m+":"+r.h],["month+H28+dayBlock28",r=>r.m+":"+r.h+":"+Math.floor((r.d-1)/28)],["month+day",r=>r.m+":"+r.d]];
const fibers=keys.map(([label,key])=>({label,J:fiber(key,r=>[r.j]),palace:fiber(key,r=>r.possiblePalaces)}));
const collisions=[];for(let m=1;m<=12;m++)for(let d=1;d<=2;d++){let a=rows.find(r=>r.m===m&&r.d===d),b=rows.find(r=>r.m===m&&r.d===d+28);collisions.push({a,b,sameH:a.h===b.h,differentJ:a.j!==b.j,disjointPalaces:a.possiblePalaces.every(p=>!b.possiblePalaces.includes(p))});}
const counts={};for(const r of rows){const a=r.HdirectPalaces,b=r.possiblePalaces;let k=!a.length?"H牛無27足地址":a.every(p=>b.includes(p))&&b.every(p=>a.includes(p))?"equalSet":a.some(p=>b.includes(p))?"partialIntersection":"disjoint";counts[k]=(counts[k]??0)+1;}
const pairStates=new Set(Array.from({length:756},(_,i)=>`${i%28}:${i%27}`)).size;
const checks=[],ok=(n,v)=>{if(!v)throw Error(n);checks.push(n)};
ok("frozen 360 records",rows.length===360&&tab.every(r=>r.length===12));
ok("108 feet and 27 unique names",feet.length===108&&Object.keys(opts).length===27);
ok("28-step day table repeated, 27-step comparator not repeated",collisions.length===24&&collisions.every(r=>r.sameH&&r.differentJ));
ok("month+H28 insufficient in 24 keys",fibers[1].J.hist[2]===24&&fibers[1].J.keys===336);
ok("day block restores comparator mansion",fibers[2].J.max===1&&fibers[2].J.keys===360);
ok("mansion label alone does not determine palace",Object.values(opts).some(s=>s.size===2)&&fibers[3].palace.max===2);
ok("day-state pair cycle 756",pairStates===756);
ok("all 360 direct label comparisons accounted",Object.values(counts).reduce((a,b)=>a+b,0)===360);
return {scope:"Frozen GZ556 28-day table and 27-day full-moon anchored comparator; latter is a conditional reconstructed nominal date model, not actual Moon or necessarily mandated by text. 108 feet physical origin unknown; palace sets from T1299 names only; same-name correspondence as candidate negative control. Do not use actual person's prediction.",H,full,tab,pal,counts,fibers,collisions,pairStates,footOptions:Object.fromEntries(Object.entries(opts).map(([h,s])=>[h,[...s]])),checks};
}
console.log(JSON.stringify(run(["角","亢","氐","房","心","尾","箕","斗","牛","女","虚","危","室","壁","奎","娄","胃","昴","毕","觜","参","井","鬼","柳","星","张","翼","轸"],["虚室奎胃毕参鬼星翼角氐心","危壁娄昴觜井柳张轸亢房尾","室奎胃毕参鬼星翼角氐心箕","壁娄昴觜井柳张轸亢房尾斗","奎胃毕参鬼星翼角氐心箕牛","娄昴觜井柳张轸亢房尾斗女","胃毕参鬼星翼角氐心箕牛虚","昴觜井柳张轸亢房尾斗女危","毕参鬼星翼角氐心箕牛虚室","觜井柳张轸亢房尾斗女危壁","参鬼星翼角氐心箕牛虚室奎","井柳张轸亢房尾斗女危壁娄","鬼星翼角氐心箕牛虚室奎胃","柳张轸亢房尾斗女危壁娄昴","星翼角氐心箕牛虚室奎胃毕","张轸亢房尾斗女危壁娄昴觜","翼角氐心箕牛虚室奎胃毕参","轸亢房尾斗女危壁娄昴觜井","角氐心箕牛虚室奎胃毕参鬼","亢房尾斗女危壁娄昴觜井柳","氐心箕牛虚室奎胃毕参鬼星","房尾斗女危壁娄昴觜井柳张","心箕牛虚室奎胃毕参鬼星翼","尾斗女危壁娄昴觜井柳张轸","箕牛虚室奎胃毕参鬼星翼角","斗女危壁娄昴觜井柳张轸亢","牛虚室奎胃毕参鬼星翼角氐","女危壁娄昴觜井柳张轸亢房","虚室奎胃毕参鬼星翼角氐心","危壁娄昴觜井柳张轸亢房尾"],["翼","角","氐","心","箕","女","室","娄","昴","觜","鬼","星"],[["狮",[["星",4],["张",4],["翼",1]]],["女",[["翼",3],["轸",4],["角",2]]],["秤",[["角",2],["亢",4],["氐",3]]],["蝎",[["氐",1],["房",4],["心",4]]],["弓",[["尾",4],["箕",4],["斗",1]]],["摩",[["斗",3],["女",4],["虚",2]]],["瓶",[["虚",2],["危",4],["室",3]]],["鱼",[["室",1],["壁",4],["奎",4]]],["羊",[["娄",4],["胃",4],["昴",1]]],["牛",[["昴",3],["毕",4],["觜",2]]],["婬",[["觜",2],["参",4],["井",3]]],["蟹",[["井",1],["鬼",4],["柳",4]]]]),null,2));
