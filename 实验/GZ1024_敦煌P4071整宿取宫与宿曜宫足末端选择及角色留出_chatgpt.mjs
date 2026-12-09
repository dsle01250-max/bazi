// GZ1024 frozen GZ1023 6f66ff5d03214173c9279e7b45a3d5d1020d2df8
function run(pal){
 const H=Array.from("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸");
 const obs=[["月","翼","女"],["日","角","秤"],["木","危","瓶"],["火","轸","女"],["土","斗","摩"],["金","角亢","秤"],["水","轸","女"],["罗","井","蟹"],["计","牛","摩"],["孛","危","瓶"],["炁","星","狮"]].map(([body,h,p])=>({body,h,p}));
 const hold=[{h:"氐",p:"蝎"},{h:"房",p:"蝎"}];
 const opts={};for(const [p,hs] of pal)for(const [h,n] of hs)(opts[h]??=[]).push({p,n});
 const split=Object.entries(opts).filter(([h,a])=>a.length===2).map(([h,a])=>({h,a}));
 const predict=(h,mode)=>{let a=opts[h];if(!a)return [];if(mode==="first")return [a[0].p];if(mode==="last")return [a.at(-1).p];if(mode==="majority")return a.filter(o=>o.n===Math.max(...a.map(x=>x.n))).map(o=>o.p);return a.map(o=>o.p);};
 const policies=["first","last","majority","all"].map(mode=>{let score=obs.map(o=>{let sets=Array.from(o.h,h=>predict(h,mode));return {...o,sets,covered:sets.every(a=>a.length>0),hit:sets.every(a=>a.includes(o.p)),unique:sets.every(a=>a.length===1)};});return {mode,score,covered:score.filter(x=>x.covered).length,hits:score.filter(x=>x.hit).length,held:hold.map(o=>({...o,pred:predict(o.h,mode),hit:predict(o.h,mode).includes(o.p)}))};});
 // enumerate arbitrary one-choice-per-split-shell policies; use all covered planet rows first, then hold out fate-text constraints.
 const assignments=[];for(let mask=0;mask<2**split.length;mask++){const map=Object.fromEntries(Object.entries(opts).map(([h,a])=>[h,a[0].p]));for(let i=0;i<split.length;i++)map[split[i].h]=split[i].a[(mask>>i)&1].p;
 if(obs.filter(o=>Array.from(o.h).every(h=>h in map)).every(o=>Array.from(o.h).every(h=>map[h]===o.p)))assignments.push({mask,map,hold:hold.every(o=>map[o.h]===o.p)});}
 const observedSplit=split.filter(x=>obs.some(o=>o.h.includes(x.h))).map(x=>x.h);
 const survivors=assignments.filter(a=>a.hold);
 const free=split.filter(x=>new Set(survivors.map(a=>a.map[x.h])).size>1).map(x=>x.h);
 const checks=[],ok=(n,v)=>{if(!v)throw Error(n);checks.push(n)};
 ok("27 labels and 9 split mansions",Object.keys(opts).length===27&&split.length===9);
 ok("Ketu Ox excluded from domain",!("牛" in opts)&&policies.every(x=>x.covered===10));
 ok("terminal-foot candidate fits all ten covered luminary labels",policies[1].hits===10);
 ok("terminal-foot predicts both held fate labels",policies[1].held.every(x=>x.hit));
 ok("majority fails Jing and held Di",!policies[2].score.find(x=>x.body==="罗").hit&&!policies[2].held[0].hit);
 ok("first and last are distinguishable from data",policies[0].hits<policies[1].hits);
 ok("survivors halve on Di holdout",assignments.length===2*survivors.length);
 ok("unobserved split choices remain ambiguous",free.length>0&&survivors.length===2**free.length);
 return {scope:"Compare name-only mapping candidates from frozen T1299 foot allocation (normalized glyphs) with P4071 mansion and 照宫 pair labels. 照 need not mean geometric membership, and actual mansion degree/phase not used. Ten covered planet rows within ONE document; 金角亢 requires both labels consistent; 牛 excluded not silently filled. Fate-role holdout within same document not an independent historical sample. First/last refer to order of the T1299 ring, not inferred Chinese coordinates. Wrap across first palace has no split mansion.",pal,obs,hold,split,observedSplit,policies,assignments,survivors,free,checks};
}
console.log(JSON.stringify(run([["狮",[["星",4],["张",4],["翼",1]]],["女",[["翼",3],["轸",4],["角",2]]],["秤",[["角",2],["亢",4],["氐",3]]],["蝎",[["氐",1],["房",4],["心",4]]],["弓",[["尾",4],["箕",4],["斗",1]]],["摩",[["斗",3],["女",4],["虚",2]]],["瓶",[["虚",2],["危",4],["室",3]]],["鱼",[["室",1],["壁",4],["奎",4]]],["羊",[["娄",4],["胃",4],["昴",1]]],["牛",[["昴",3],["毕",4],["觜",2]]],["婬",[["觜",2],["参",4],["井",3]]],["蟹",[["井",1],["鬼",4],["柳",4]]]]),null,2));
