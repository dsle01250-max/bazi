import {readFileSync} from 'node:fs';
function run(old){
 const W=x=>1+((x-1)%9+9)%9,A=[0,-1,-2,-3,0,1,2,3,4,5];
 // 造命宗镜集阴九局原影：从右至左六旬，右数为值符宫、左数为值使宫；单次目读。
 const right=["9123987654","8123987654","7123987654","6123987654","5123987654","4123987654"];
 const left=["9876543219","8765432198","7654321987","6543219876","5432198765","4321987654"];
 const rows=Array.from({length:60},(_,t)=>{const x=Math.floor(t/10),z=t%10,o=9-x,d=W(o-z),v0=W(9-(z===0?x:A[z])),v1=W(o-A[z]);return {t,x,z,o,d,v0,v1,sourceStar:+right[x][z],sourceGate:+left[x][z]}});
 const score=(f,g,rs=rows)=>rs.filter(x=>x[f]===x[g]).length;
 const matches={absolute:score("v0","sourceStar"),relative:score("v1","sourceStar"),rawGate:score("d","sourceGate"),holdoutAbsolute:score("v0","sourceStar",rows.slice(10)),holdoutRelative:score("v1","sourceStar",rows.slice(10)),discriminating:rows.filter(x=>x.v0!==x.v1).length};
 const center=[2,4,5,6,8].map(p=>({p,match:rows.filter(x=>(x.d===5?p:x.d)===x.sourceGate).length}));
 // 冬至起八节，季候按立春/立夏/立秋/立冬更换，非原书逐日表；eight 为诊断候选。
 const policies={fixed2:Array(8).fill(2),fixed6:Array(8).fill(6),solstice:[8,8,8,8,2,2,2,2],quarter:[6,8,8,4,4,2,2,6],eight:[1,8,3,4,9,2,7,6]};
 const reflection=Object.entries(policies).map(([name,p])=>({name,p,pairSums:p.slice(0,4).map((v,i)=>v+p[i+4]),reflected:p.slice(0,4).filter((v,i)=>v+p[i+4]===10).length}));
 // 冻结 GZ625.D 的72个五日局，仅将其已知原始使宫按12时归并；非实历、无拆补。
 const dayRows=old.D.flatMap(row=>Array.from({length:5},(_,day)=>{const hours=Array.from({length:12},(_,h)=>day*12+h).filter(t=>W(row.K+row.e*(Math.floor(t/10)+t%10))===5);return {...row,day,hours,count:hours.length}}));
 const hist={};for(const r of dayRows)hist[r.count]=(hist[r.count]||0)+1;
 const annual={days:dayRows.length,total:dayRows.reduce((a,b)=>a+b.count,0),any:dayRows.filter(x=>x.count>0).length,whole:dayRows.filter(x=>x.count===12).length,hist,thresholdTwo:dayRows.filter(x=>x.count>=2).length};
 const assertions={sixty:rows.length===60,absolute:matches.absolute===60,relative:matches.relative===15,holdout:matches.holdoutAbsolute===50&&matches.holdoutRelative===5,discriminating:matches.discriminating===45,rawGate:matches.rawGate===60,rawOnly:center.filter(x=>x.match===60).length===1,seasonalReflections:reflection.filter(x=>x.reflected===4).map(x=>x.name).join(",")==="solstice,quarter,eight",dayCount:annual.days===360&&annual.total===480,dayHistogram:hist[1]===240&&hist[2]===120&&annual.any===360&&annual.whole===0};
 return {scope:"One visual transcription of Zao Ming Zong Jing Ji Yin 9; field identity inferred from GZ293 fixed rule and adjacent diagram labels. GZ625 relative candidate unchanged. Seasonal projection conditional; not a native 72/18 day reading.",right,left,rows,matches,center,reflection,dayRows,annual,assertions};
}
const out=run(JSON.parse(readFileSync(new URL('../原始证据/GZ625_阳一局六十时与幻图反射实际输出_chatgpt.json',import.meta.url),'utf8')));if(!Object.values(out.assertions).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out,null,2));
