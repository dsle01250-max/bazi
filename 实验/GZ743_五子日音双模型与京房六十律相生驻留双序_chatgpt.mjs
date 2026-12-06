import {readFileSync} from "node:fs";
function run(frozen,nayin){
 const mod=(x,n)=>(x%n+n)%n, checks=[],ok=(n,b)=>{if(!b)throw Error(n);checks.push(n)};
 const names=frozen.months.map(x=>x.base),roles=["徵","商","羽","角","宮"],offset={宮:0,商:2,角:4,徵:7,羽:9},el={宮:"土",商:"金",角:"木",徵:"火",羽:"水"};
 const expected=[[0,5,"徵"],[12,3,"羽"],[24,0,"宮"],[36,10,"商"],[48,8,"角"]];
 const stems="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥";
 const days=Array.from({length:60},(_,d)=>{const role=roles[d%5],b=mod(-Math.floor(mod(d-24,60)/5),12),r2=["徵","羽","宮","商","角"][Math.floor(d/12)],b2=mod(d%12-offset[r2],12);return {d,day:stems[d%10]+branches[d%12],qian:{base:b,pipe:names[b],role,element:el[role],tone:mod(b+offset[role],12)},branch:{base:b2,pipe:names[b2],role:r2,element:el[r2],tone:d%12},nayin:nayin[d].element}});
 const hits=(key)=>expected.filter(([d,b,r])=>days[d][key].base===b&&days[d][key].role===r).length;
 const distinct=key=>new Set(days.map(x=>x[key].base+"/"+x[key].role)).size;
 ok("five anchor both",hits("qian")===5&&hits("branch")===5);
 ok("both bijective",distinct("qian")===60&&distinct("branch")===60);
 const cmp={base:days.filter(x=>x.qian.base===x.branch.base).length,role:days.filter(x=>x.qian.role===x.branch.role).length,joint:days.filter(x=>x.qian.base===x.branch.base&&x.qian.role===x.branch.role).length,tone:days.filter(x=>x.qian.tone===x.branch.tone).length};
 ok("frozen nayin address",nayin.every((x,i)=>x.i===i&&x.pillar===days[i].day));
 const scores=["qian","branch"].map(k=>({k,same:days.filter(x=>x[k].element===x.nayin).length,phase:Array.from({length:60},(_,p)=>({p,same:days.filter((x,i)=>days[(i+p)%60][k].element===x.nayin).length}))}));
 const nextText=["林鐘 謙待 去滅 安度 歸嘉 否與","夷則 解形 去南 分積","南呂 白呂 結躬 歸期 未卯 夷汗","無射 閉掩 鄰齊 期保","應鐘 分烏 遲內 未育 遲時 色育","執始 丙盛 分動 質末","大呂 - 分否 凌陰 少出","太蔟 未知 時息 屈齊 隨期 形晉","夾鐘 開時 族嘉 爭南","姑洗 南授 變虞 路時 形始 依行","中呂 南中 內負 物應","蕤賓 南事 盛變 離宮 制時"].join(" ").split(" ");
 const map=new Map(frozen.rows.map(x=>[x.name,x]));ok("printed edges 60",nextText.length===60&&nextText.every(x=>x==="-"||map.has(x)));
 let n="黃鐘",chain=[];while(n!=="-"&&chain.length<=60){const x=map.get(n);if(!x)throw Error(n);chain.push({...x,g:chain.length});n=nextText[x.i]}
 ok("path 60",chain.length===60&&new Set(chain.map(x=>x.name)).size===60&&chain[59].name==="南事");
 const rat=chain.map(x=>{let num=2n**BigInt(x.g),den=3n**BigInt(x.g);while(2n*num<=den)num*=2n;return {...x,num:String(num),den:String(den)}});
 const sorted=[...rat].sort((a,b)=>{let z=BigInt(b.num)*BigInt(a.den)-BigInt(a.num)*BigInt(b.den);return z>0n?1:z<0n?-1:0});
 const orderDiff=sorted.map((x,i)=>({i,expected:frozen.rows[i].name,actual:x.name})).filter(x=>x.expected!==x.actual);
 ok("exact pitch length sort",orderDiff.length===0);
 const one=chain.filter(x=>x.days===1).map(x=>({g:x.g,name:x.name,i:x.i,start:x.start}));
 ok("first seven generator indexes",one.map(x=>x.g).join()==="0,1,2,3,4,5,6");
 const annual=Array.from({length:10},(_,y)=>({y,dayShift:mod(366*y,60),roleShift:mod(366*y,5),blockShift:mod(366*y,12)}));
 const full=Array.from({length:366},(_,t)=>{let x=frozen.rows.find(r=>t>=r.start&&t<r.end);return {t,pipe:x.name,group:x.m,day:days[t%60].day,qian:days[t%60].qian.base,branch:days[t%60].branch.base}});
 const alignment=Array.from({length:60},(_,p)=>({p,qian:full.filter(x=>x.group===days[(x.t+p)%60].qian.base).length,branch:full.filter(x=>x.group===days[(x.t+p)%60].branch.base).length}));
 return {checks,days,cmp,nayinScores:scores,chain:rat,orderDiff,one,annual,alignment,max:{qian:Math.max(...alignment.map(x=>x.qian)),branch:Math.max(...alignment.map(x=>x.branch))},scope:"Qian 5-day reverse block is inferred from start 戊子 and five anchor claims, not full printed day table. Independent branch-grid expansion is conditional, both match all five. Exact ideal octave reduced 2/3 powers vs received 60-name directed generation; compare named order only, no historical acoustics validation. Annual base alignment is synthetic, not historical dates."};
}
const read=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(run(read("原始证据/GZ742_京房六十律三百六十六日与中央土宫声双址反证实际输出_chatgpt.json"),read("原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json").sex),null,2));
