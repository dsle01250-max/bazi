// GZ1025 frozen GZ1024 575619b3ee81e15ac0c66e01243246f8dbd89b66
function run(pal,obs,hold){
const H=Array.from("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"),width=[12,9,15,5,5,18,11,26,8,12,10,17,16,9,16,12,14,11,16,2,9,33,4,15,7,18,18,17];
const groups=[["秤","辰","寿星","郑","角亢"],["蝎","卯","大火","宋","氐房心"],["弓","寅","析木","燕","尾箕"],["摩","丑","星纪","吴越","斗牛女"],["瓶","子","玄枵","齐","虚危"],["鱼","亥","娵訾","卫","室壁"],["羊","戌","降娄","鲁","奎娄胃"],["牛","酉","大梁","赵","昴毕"],["婬","申","实沈","晋魏","觜参"],["蟹","未","鹑首","秦","井鬼"],["狮","午","鹑火","周","柳星张"],["女","巳","鹑尾","楚","翼轸"]];
const degreeStarts=[["摩","斗",12],["瓶","女",8],["鱼","危",16],["羊","奎",5],["牛","胃",7],["婬","毕",12],["蟹","井",16],["狮","柳",9],["女","张",18],["秤","轸",12],["蝎","氐",5],["弓","尾",10]];
const states=H.flatMap((h,i)=>Array.from({length:width[i]},(_,d)=>({h,d:d+1}))),N=states.length,find=(h,d)=>states.findIndex(s=>s.h===h&&s.d===d);
const anchors=degreeStarts.map(([p,h,d])=>({p,h,d,i:find(h,d)})).sort((a,b)=>a.i-b.i);
const han=states.map((s,i)=>({...s,p:(anchors.filter(a=>a.i<=i).at(-1)??anchors.at(-1)).p}));
const geo=Object.fromEntries(groups.flatMap(([p,b,c,g,hs])=>Array.from(hs,h=>[h,{p,b,c,g}])));
const opts={};for(const [p,a] of pal)for(const [h,n] of a)(opts[h]??=[]).push({p,n});
const rows=H.map(h=>{let a=han.filter(s=>s.h===h);return {h,footLast:opts[h]?.at(-1)?.p??null,geo:geo[h].p,hanFirst:a[0].p,hanLast:a.at(-1).p,hanSet:[...new Set(a.map(s=>s.p))]}});
const country=["楚","郑","齐","楚","吴越","郑","楚","秦","吴越","齐","周"];
const candidates=obs.map((o,i)=>{let a=Array.from(o.h,h=>rows.find(r=>r.h===h));return {...o,country:country[i],geoHit:a.every(r=>r.geo===o.p),countryHit:a.every(r=>geo[r.h].g===country[i]),footHit:a.every(r=>r.footLast===o.p),hanFirstHit:a.every(r=>r.hanFirst===o.p),hanLastHit:a.every(r=>r.hanLast===o.p),hanPossible:a.every(r=>r.hanSet.includes(o.p))}});
const points=[["日","角",8,"秤"],["木","危",3,"瓶"],["计","牛",3,"摩"]].map(([body,h,d,p])=>({body,h,d,p,han:han.find(s=>s.h===h&&s.d===d).p,geo:geo[h].p}));
const compare=rows.filter(r=>r.footLast&&r.footLast!==r.geo);
const metrics=Object.fromEntries(["geoHit","countryHit","footHit","hanFirstHit","hanLastHit","hanPossible"].map(k=>[k,candidates.filter(x=>x[k]).length]));
const same=rows.filter(x=>x.footLast===x.geo).length;
const checks=[],ok=(s,v)=>{if(!v)throw Error(s);checks.push(s)};
ok("28 geographic addresses",Object.keys(geo).length===28);
ok("Han raw integer widths sum 365; fractional tail not supplied",N===365);
ok("12 boundaries all valid",anchors.length===12&&anchors.every(a=>a.i>=0));
ok("geographic mapping covers all 11 records and country labels",metrics.geoHit===11&&metrics.countryHit===11);
ok("only Kui and Liu distinguish foot-last from geographic on shared labels",compare.map(x=>x.h).join("")==="奎柳"&&same===25);
ok("four previously unobserved split hosts agree in both candidate maps",["虚","室","昴","觜"].every(h=>{let r=rows.find(x=>x.h===h);return r.geo===r.footLast}));
ok("all three explicitly numbered points compatible with Han prototype",points.every(p=>p.han===p.p));
ok("geographic mapping not same as complete Han last-degree mapping",rows.some(r=>r.hanLast!==r.geo));
ok("the two discriminating mansions absent in P4071 position rows",compare.every(r=>!obs.some(o=>o.h.includes(r.h))));
ok("fate holdout does not distinguish geographic and foot last",hold.every(o=>geo[o.h].p===o.p&&opts[o.h].at(-1).p===o.p));
return {scope:"Frozen P4071 labels, T1299 foot map, T1308 geographic groups (風 normalized 箕 as candidate), branches matched to Chinese twelve ci then conventional zodiac names; geographic and zodiac role correspondence is tested, not asserted same physical partition. Han integer degree grid only, not 365.25 continuous historical sky; no epochs mixed. P4071 country comparison repeated within same document, not 11 independent witnesses. No new astronomical ephemeris.",H,width,groups,degreeStarts,rows,candidates,metrics,points,compare,same,checks};
}
console.log(JSON.stringify(run([["狮",[["星",4],["张",4],["翼",1]]],["女",[["翼",3],["轸",4],["角",2]]],["秤",[["角",2],["亢",4],["氐",3]]],["蝎",[["氐",1],["房",4],["心",4]]],["弓",[["尾",4],["箕",4],["斗",1]]],["摩",[["斗",3],["女",4],["虚",2]]],["瓶",[["虚",2],["危",4],["室",3]]],["鱼",[["室",1],["壁",4],["奎",4]]],["羊",[["娄",4],["胃",4],["昴",1]]],["牛",[["昴",3],["毕",4],["觜",2]]],["婬",[["觜",2],["参",4],["井",3]]],["蟹",[["井",1],["鬼",4],["柳",4]]]],[{"body":"月","h":"翼","p":"女"},{"body":"日","h":"角","p":"秤"},{"body":"木","h":"危","p":"瓶"},{"body":"火","h":"轸","p":"女"},{"body":"土","h":"斗","p":"摩"},{"body":"金","h":"角亢","p":"秤"},{"body":"水","h":"轸","p":"女"},{"body":"罗","h":"井","p":"蟹"},{"body":"计","h":"牛","p":"摩"},{"body":"孛","h":"危","p":"瓶"},{"body":"炁","h":"星","p":"狮"}],[{"h":"氐","p":"蝎"},{"h":"房","p":"蝎"}]),null,2));
