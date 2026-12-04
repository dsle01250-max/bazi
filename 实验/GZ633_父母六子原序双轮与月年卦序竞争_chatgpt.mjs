import {readFileSync} from 'node:fs';
function run(old,soil){
 const order=["乾","坤","震","巽","坎","离","艮","兑"],mod=(a,b)=>((a%b)+b)%b;
 const rod=order.flatMap(k=>Array(old.counts[k]).fill(old.male.includes(k)?"阳":"阴")),center=Array(9).fill("土");
 const candidates=[{name:"正序中心前",a:[...center,...rod]},{name:"正序中心后",a:[...rod,...center]},{name:"逆序中心前",a:[...center,...rod.slice().reverse()]},{name:"逆序中心后",a:[...rod.slice().reverse(),...center]}];
 const target=Array.from({length:90},(_,i)=>i<36?"阳":i<72?"阴":"土"),tail=soil.days.slice(0,90).map(x=>x.old),middle=soil.days.slice(0,90).map(x=>x.middle);
 const stat=(a,b)=>({same:a.filter((x,i)=>x===b[i]).length,intersection:a.filter((x,i)=>x===true&&b[i]===true).length});
 const longest=a=>{let n=0,m=0;for(const x of a){n=x==="土"?n+1:0;m=Math.max(m,n)}return m};
 const rows=candidates.flatMap(A=>candidates.map(B=>{const a=A.a.concat(B.a),t=a.map(x=>x==="土");return {A:A.name,B:B.name,a,tail:stat(t,tail),middle:stat(t,middle),same:stat(a,target).same,longest:longest(a),rotationBest:Math.max(...Array.from({length:90},(_,p)=>a.filter((x,i)=>x===target[mod(i+p,90)]).length)),sameRounds:A.name===B.name}}));
 const max=k=>Math.max(...rows.map(x=>x[k])),fixed={same:max("same"),rotation:max("rotationBest"),tail:Math.max(...rows.map(x=>x.tail.intersection)),middle:Math.max(...rows.map(x=>x.middle.intersection)),longest:max("longest")};
 const monthly="乾 坤 屯 蒙 需 讼 师 比 小畜 履 泰 否 同人 大有 谦 豫 随 蛊 临 观 噬嗑 贲 剥 复 无妄 大畜 颐 大过 坎 离 咸 恒 遯 大壮 晋 明夷 家人 睽 蹇 解 损 益 夬 姤 萃 升 困 井 革 鼎 震 艮 渐 归妹 丰 旅 巽 兑 涣 节 中孚 小过 既济 未济".split(" ").filter(k=>!["乾","坤","坎","离"].includes(k));
 const annual="中孚 复 屯 谦 睽 升 临 小过 蒙 益 渐 泰 需 随 晋 解 大壮 豫 讼 蛊 革 夬 旅 师 比 小畜 乾 大有 家人 井 咸 姤 鼎 丰 涣 履 遯 恒 节 同人 损 否 巽 萃 大畜 贲 观 归妹 无妄 明夷 困 剥 艮 既济 噬嗑 大过 坤 未济 蹇 颐".split(" ");
 const comparisons=[];for(const e of [1,-1])for(let p=0;p<60;p++){const v=monthly.map((_,i)=>annual[mod(p+e*i,60)]);comparisons.push({e,p,match:monthly.filter((x,i)=>v[i]===x).length})}
 const common=monthly.filter(x=>annual.includes(x)),onlyMonthly=monthly.filter(x=>!annual.includes(x)),onlyAnnual=annual.filter(x=>!monthly.includes(x));
 const assertions={oldBudget:rod.length===36&&old.native.length===2,round45:candidates.every(x=>x.a.length===45),doubleBudget:rows.every(x=>["阳","阴","土"].map(k=>x.a.filter(y=>y===k).length).join()==="36,36,18"),sameRoundNoJoin:rows.filter(x=>x.sameRounds).every(x=>x.longest===9),oppositeCenterJoin:rows.filter(x=>x.longest===18).length===4,notTarget:fixed.same<90&&fixed.rotation<90,annualMonthly:monthly.length===60&&annual.length===60&&new Set(monthly).size===60&&new Set(annual).size===60,common58:common.length===58&&onlyMonthly.join()==="震,兑"&&onlyAnnual.join()==="乾,坤",notPermutation:Math.max(...comparisons.map(x=>x.match))<58};
 return {scope:"Counter order is textual assembly order, duration=counter count and two cycles are deliberately conditional negative-control hypotheses, not source calendar. Center placed before/after independent of rod order to test competing sequential readings. Annual list from Yiwei quotation in Yu Yue analysis; monthly list canonical King Wen minus four as explicitly stated in Cantongqi Fahui. Both cycles nominal only.",order,rod,candidates,rows,fixed,monthly,annual,common,onlyMonthly,onlyAnnual,comparisons,bestHex:Math.max(...comparisons.map(x=>x.match)),assertions};
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const out=run(read('../原始证据/GZ632_阴阳卦筹与秋土双九实际输出_chatgpt.json'),read('../原始证据/GZ620_中气双九与季末土旺实际输出_chatgpt.json'));if(!Object.values(out.assertions).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out,null,2));
