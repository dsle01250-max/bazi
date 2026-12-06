import {readFileSync} from 'node:fs';
function run(comb,tri,mix,old){
const checks=[],ok=(s,v)=>{if(!v)throw Error(s);checks.push(s)},mod=(x,n)=>(x%n+n)%n,bs=[..."子丑寅卯辰巳午未申酉戌亥"],gs=[..."甲乙丙丁戊己庚辛壬癸"],e=[..."木火土金水"];
const bi=z=>bs.indexOf(z),gi=z=>gs.indexOf(z),by=Object.fromEntries(tri.addresses.map(x=>[x.branch,x])),mx=Object.fromEntries(mix.branches.map(x=>[x.branch,x])),cb=Object.fromEntries(comb.rows.map(x=>[x.z,x]));
const src=[..."卯戌巳子辰申午丑寅酉未亥"],X=src.map(bi),p=[3,1,2,0];
const rows=bs.map((z,i)=>{const x=by[z],out=src[i],y=by[out];return{z,out,q:x.q,r:x.r,t:x.t,trine:x.trine,targetQ:y.q,targetSeason:y.season,targetR:y.r,computed:tri.addresses.find(k=>k.q===p[x.t]&&k.r===x.r).branch,combination:out===cb[z].C,harm:out===cb[z].harmCandidate,opposition:out===cb[z].O,parityPreserved:i%2===bi(out)%2}});
ok("source punishment agrees with frozen GZ610",X.every((v,i)=>v===old.X[i]));
ok("trine to season factorization all twelve and stage preservation",rows.every(x=>x.out===x.computed&&x.r===x.targetR));
function perm(xs){return xs.length===0?[[]]:xs.flatMap((x,i)=>perm(xs.filter((_,j)=>j!==i)).map(y=>[x,...y]))}
const perms=perm([0,1,2,3]).map(p=>({p,score:rows.filter(x=>p[x.t]===x.targetQ).length}));
ok("unique direction permutation among 24",perms.filter(x=>x.score===12).length===1);
const cycles=[],seen=new Set;for(let i=0;i<12;i++){if(seen.has(i))continue;let c=[],j=i;while(!seen.has(j)){seen.add(j);c.push(bs[j]);j=X[j]}cycles.push(c)}
ok("source stage retained but parity not universally retained",rows.every(x=>x.r===x.targetR)&&rows.some(x=>!x.parityPreserved));
const overlaps={combination:rows.filter(x=>x.combination).map(x=>x.z+x.out),harm:rows.filter(x=>x.harm).map(x=>x.z+x.out),opposition:rows.filter(x=>x.opposition).map(x=>x.z+x.out)};
ok("directed overlap counts 1/1/2",JSON.stringify(Object.values(overlaps).map(x=>x.length))==="[1,1,2]");
const stemTo=["申","酉","子","亥","寅","卯","午","巳","辰戌","丑未"],branchTo=[..."戊乙庚辛甲癸壬乙丙丁甲己"],sp=g=>e[Math.floor(gi(g)/2)],bp=z=>mx[z].sourceMain,controller=v=>e[mod(e.indexOf(v)-2,5)];
const edges=[...bs.map((z,i)=>({kind:"branch_to_stem",from:z,to:branchTo[i],fromPhase:bp(z),toPhase:sp(branchTo[i]),parity:i%2===gi(branchTo[i])%2})),...gs.flatMap((g,i)=>[...stemTo[i]].map(z=>({kind:"stem_to_branch",from:g,to:z,fromPhase:sp(g),toPhase:bp(z),parity:i%2===bi(z)%2})))];
ok("24 named cross-layer edges select controller and preserve parity",edges.length===24&&edges.every(x=>x.parity&&x.toPhase===controller(x.fromPhase)));
const component=from=>{const got=new Set([from]),q=[from];while(q.length){const v=q.shift();for(const x of edges.filter(x=>x.from===v)){if(!got.has(x.to)){got.add(x.to);q.push(x.to)}}}return [...got].sort()};
const reachSets=[...gs,...bs].map(z=>({z,reachable:component(z)}));
ok("two strongly connected components of eleven addresses",reachSets.every(x=>x.reachable.length===11)&&new Set(reachSets.map(x=>x.reachable.join(""))).size===2);
const second=bs.map((z,i)=>({z,through:branchTo[i],outputs:[...stemTo[gi(branchTo[i])]]}));
ok("cross-layer two-step output nonfunctional at Si Wu",second.filter(x=>x.outputs.length===2).map(x=>x.z).join("")==="巳午");
ok("four earth addresses compress to two stem addresses",new Set(bs.filter(z=>bp(z)==="土").map(z=>branchTo[bi(z)])).size===2);
const clash=bs.map(z=>({z,opposite:cb[z].O,r:by[z].r,sourceStage:by[z].stage,chong:by[z].r!==2,po:by[z].r!==0,explicitStage:by[z].r===0?"生":by[z].r===1?"王及异行死":"异行死（别段称葬）"}));
ok("opposite preserves stages and source distinction 4+4+4",clash.every(x=>by[x.opposite].r===x.r)&&clash.filter(x=>x.chong&&!x.po).length===4&&clash.filter(x=>x.po&&!x.chong).length===4&&clash.filter(x=>x.chong&&x.po).length===4);
const stageComparison=[["卯","水"],["午","木"],["酉","火"],["子","金"]].map(([z,death])=>({z,death,otherRole:mx[z].spatialRole,otherElement:mx[z].spatialGuest}));
ok("middle-position death agrees with two earlier spatial fields; others coexist",stageComparison.filter(x=>x.otherRole==="死"&&x.otherElement===x.death).length===2);
const supportSource=[["木","水"],["水","金"],["金","土"],["土","火"],["火","木"]],restraintSource=[["木","火"],["火","土"],["土","金"],["金","水"],["水","木"]];
ok("support is reverse of production, restraint forward, distinct from control",supportSource.every(([a,b])=>restraintSource.some(([x,y])=>a===y&&b===x))&&restraintSource.every(([a,b])=>e[mod(e.indexOf(a)+1,5)]===b&&e[mod(e.indexOf(a)+2,5)]!==b));
const seasonalGate=[{role:"抑",condition:"合德",result:"非害"},{role:"抑",condition:"刑克",result:"凶加重"},{role:"父母",condition:"旺相有气",result:"真父母"},{role:"父母",condition:"无旺相而有死没",result:"宗庙鬼神"},{role:"子",condition:"有气",result:"儿子福助"},{role:"子",condition:"无气",result:"财帛功德"},{role:"害",condition:"有救",result:"可缓解"},{role:"克",condition:"衰者遇旺者",result:"可反制"}];
return{scope:"Kyoto vol2 L59–85, NLC scan pp38–44. Typed graph mathematical factorization, not claim ancient algebra or predictive validity. Cross-punishment input named before 刑在, output controller, not necessarily actor. No quantitative priority for concurrent de/ke, no independent early Wing Feng manuscript. No actual historical day generator.",checks,failedInitialAssertion:{expected:[1,1,1],actual:Object.values(overlaps).map(x=>x.length),pass:false,reason:"missed 未→丑 opposition, revised from source array"},rows,perms,cycles,overlaps,edges,reachSets,second,clash,stageComparison,supportSource,restraintSource,seasonalGate,threePunishmentExample:{day:"寅",hour:"申",externalDirection:"巳",chain:["寅","巳","申"]}};
}
const paths=["../原始证据/GZ767_五行大义六合逆行与五合五离德门控实际输出_chatgpt.json","../原始证据/GZ749_用户四生四墓土枢纽与跨文明三合四元素双坐标实际输出_chatgpt.json","../原始证据/GZ763_五行大义体杂支干杂方位杂多层读出反证实际输出_chatgpt.json","../原始证据/GZ610_伏吟刑冲实际输出_chatgpt.json"];
console.log(JSON.stringify(run(...paths.map(x=>JSON.parse(readFileSync(new URL(x,import.meta.url),'utf8')))),null,2));
