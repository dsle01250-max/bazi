// GZ350: transcribed Hou Hanshu 91, historical raw values kept.
function run(){
const raw=`黃鐘 177147 1 林鐘 90 0
色育 176776 6 謙待 89 15973
執始 174762 6 去滅 88 15516
丙盛 172410 6 安度 87 11679
分動 170089 6 歸嘉 86 8152
質末 167800 6 否與 85 4945
大呂 165888 8 夷則 84 5508
分否 163654 8 解形 83 2851
凌陰 161452 8 去南 82 514
少出 159280 6 分積 80 18160
太蔟 157464 1 南呂 80 0
未知 157134 6 白呂 79 16383
時息 155344 6 結躬 78 18166
屈齊 153253 6 歸期 77 16939
隨期 151190 6 未卯 76 15992
形晉 149155 6 夷汗 75 15325
夾鐘 147456 6 無射 74 18018
開時 145470 8 閉掩 73 17841
族嘉 143513 8 鄰齊 72 17954
爭南 141582 8 期保 71 18327
姑洗 139968 1 應鐘 71 2187
南授 139670 6 分烏 70 18930
變虞 138084 6 遲內 70 3030
路時 136225 6 未育 69 4123
形始 134392 5 遲時 68 5476
依行 132582 7 色育 67 7059
中呂 131072 8 執始 66 11642
南中 129308 7 丙盛 65 13685
內負 127567 8 分動 64 15958
物應 125850 7 質末 63 18471
蕤賓 124416 1 大呂 63 4131
南事 124154 7 - 63 1531
盛變 122741 7 分否 62 7064
離宮 121819 7 凌陰 61 10227
制時 119460 8 少出 60 13620
林鐘 118098 1 太蔟 60 0
謙待 117851 5 未知 59 17213
去滅 116508 7 時息 59 3783
安度 114940 6 屈齊 58 7786
歸嘉 113393 6 隨期 57 11999
否與 111867 5 形晉 56 16422
夷則 110592 8 夾鐘 56 3672
解形 119103 8 開時 55 8465
去南 107635 8 族嘉 54 13468
分積 106188 7 爭南 53 18681
南呂 104976 1 姑洗 53 6561
白呂 104756 5 南授 53 4371
結躬 103563 6 變虞 52 12114
歸期 102169 6 路時 51 17857
未卯 100794 6 形始 51 4087
夷汗 99437 7 依行 50 10220
無射 98304 8 中呂 49 18573
閉掩 96980 8 南中 49 5333
鄰齊 95675 7 內負 48 11966
期保 94388 8 物應 47 18779
應鐘 93312 1 蕤賓 47 8019
分烏 93117 7 南事 47 6059
遲內 92056 8 盛變 46 15142
未育 90817 8 離宮 46 2752
遲時 89595 6 制時 45 10215`;
let start=0;const d=raw.split("\n").map((s,i)=>{let [name,v,days,next,q,r]=s.split(" ");let row={name,v:+v,days:+days,next,i,q:+q,r:+r,start,fromZhun:(+q*19683 + +r)/10};start+=+days;return row});
const map=Object.fromEntries(d.map(x=>[x.name,x]));let seq=[],p="黃鐘";while(p!=="-"&&seq.length<61){seq.push(map[p]);p=map[p].next}
let num=177147n,den=1n, floor=177147, round=177147, ceil=177147;const rows=[];for(let i=0;i<seq.length;i++){let r=seq[i],x=Number(num)/Number(den);rows.push({...r,gen:i,exact:x,floor,round,ceil,branch:i*7%12});let a=4n*num>3n*177147n*den?2:4;num*=BigInt(a);den*=3n;floor=Math.floor(floor*a/3);round=Math.round(round*a/3);ceil=Math.ceil(ceil*a/3)}
const modes={endFloor:r=>Math.floor(r.exact),endRound:r=>Math.round(r.exact),endCeil:r=>Math.ceil(r.exact),floor:r=>r.floor,round:r=>r.round,ceil:r=>r.ceil};
const stats=(key)=>Object.fromEntries(Object.entries(modes).map(([k,f])=>[k,{match:rows.filter(r=>r[key]===f(r)).length,mae:rows.reduce((s,r)=>s+Math.abs(r[key]-f(r)),0)/60,max:Math.max(...rows.map(r=>Math.abs(r[key]-f(r))))}]));
const sorted=[...rows].sort((a,b)=>b.exact-a.exact);
const base=rows.filter(r=>r.gen<12).sort((a,b)=>a.i-b.i);const groups=base.map((r,j)=>{const e=base[j+1]?.i??60;const a=rows.filter(x=>x.i>=r.i&&x.i<e);return {name:r.name,rank:r.i,start:r.start,count:e-r.i,days:a.reduce((s,x)=>s+x.days,0),genSame:a.filter(x=>x.branch===r.branch).length}});
const T=n=>(Math.floor(n%10/2)+Math.floor(n%12/2)%3)%5;const mod=(n,m)=>(n%m+m)%m;
const actualDays=Array.from({length:start},(_,t)=>d.find(x=>t>=x.start&&t<x.start+x.days).i);
const align=Array.from({length:60},(_,offset)=>({offset,same:actualDays.filter((rank,t)=>rank===mod(t+offset,60)).length})).sort((a,b)=>b.same-a.same);
const fixedGen=new Set(rows.map(r=>[r.branch,Math.floor(r.gen/12)].join())).size;
const phaseT=Array.from({length:60},(_,a)=>[a,...[1,-1].map(e=>{const m=Array.from({length:5},()=>Array(5).fill(0));for(const r of rows)m[Math.floor(r.gen/12)][T(mod(a+e*r.gen,60))]++;return m.reduce((s,x)=>s+Math.max(...x),0)})]);
return {rows,rawDays:start,daysHist:Object.fromEntries([1,5,6,7,8].map(x=>[x,d.filter(r=>r.days===x).length])),mismatchZhun:d.filter(r=>r.v!==r.fromZhun),rawStats:stats("v"),zhunStats:stats("fromZhun"),sortedExact:sorted.filter((r,i)=>r.i===i).length,groups,fixedGen,bestDayRank:align[0],bestToneByBlock:Math.max(...phaseT.flatMap(r=>r.slice(1))),toneBase:T(0),last:rows.at(-1)};
}
console.log(JSON.stringify(run(),null,2));
