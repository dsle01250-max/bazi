// GZ433: JiaZi=0, xun=floor(index/10). Conditional named month m=1..12, branch m+1 and five-tiger stem. No civil date conversion.
function run(){
const mod=(x,n=12)=>(x%n+n)%n, stems="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥",name=j=>stems[j%10]+branches[j%12],idx=s=>Array.from({length:60},(_,j)=>j).find(j=>name(j)===s);
const raw=[["宫", "戊辰",["乙丑","己巳","癸酉"],"clear electronic transcription"],["商","辛丑",["甲午","戊戌","壬寅"],"Yingyuan electronic transcription"],["角","乙未",["丙申","庚子","甲辰"],"甲辰 conditional from Dili PDF extraction; Yingyuan OCR 甲衣"],["徵","丙戌",["丁亥","辛卯","乙未"],"clear electronic transcription"],["羽","壬辰",null,"unreadable"]];
const rows=raw.map(([s,g,words,quality])=>{const G=idx(g),v=words?.map(idx).sort((a,b)=>a-b);return {s,g,G,quality,words,v,xun:v?[...new Set(v.map(j=>Math.floor(j/10)))]:null,offset:v?v.map(j=>j-G):null,sameXun:v?v.every(j=>Math.floor(j/10)===Math.floor(G/10)):null,stride4:v?v[1]-v[0]===4&&v[2]-v[1]===4:null,oppositePrediction:v?v.map(j=>name(mod(j+30,60))):null}});
const mp=(y,m)=>{const stem=mod(2*(y%5)+2+m-1,10),b=mod(m+1);return Array.from({length:60},(_,j)=>j).find(j=>j%10===stem&&j%12===b)};
const all=[];for(let y=0;y<60;y++){const a=y%2===0?1:7;for(let m=1;m<=12;m++){let p=mp(y,m),b=p%12;let t=[4,10].find(x=>mod(y%12+x-a)===b);if(t!==undefined)all.push({y,m,p,kind:t===4?"罡":"魁",same:Math.floor(y/10)===Math.floor(p/10)})}}
const summary=Object.fromEntries([0,1].map(k=>{let x=all.filter(r=>r.y%2===k);return [k?"阴":"阳",{coarse:x.length,same:x.filter(r=>r.same).length,gang:x.filter(r=>r.kind==="罡"&&r.same).length,kui:x.filter(r=>r.kind==="魁"&&r.same).length,yearDistribution:Object.fromEntries([0,1,2].map(n=>[n,Array.from({length:60},(_,y)=>y).filter(y=>y%2===k&&x.filter(r=>r.y===y&&r.same).length===n).length]))}]}));
const ex=[0,1].map(y=>({year:name(y),rows:all.filter(r=>r.y===y).map(r=>({month:r.m,pillar:name(r.p),kind:r.kind,same:r.same}))}));
const combo=Array.from({length:8},(_,n)=>{let bits=[n&1,(n>>1)&1,(n>>2)&1],s=bits.reduce((a,b)=>a+b);return {bits,s,majority:s>=2,unanimity:s===3,firstGate:!!bits[0]&&s>=2}});
const out={rows,singleXun:rows.filter(r=>r.sameXun).length,known:rows.filter(r=>r.words).length,stride4:rows.filter(r=>r.stride4).length,summary,coarse:all.length,same:all.filter(r=>r.same).length,examples:ex,all,combo,majorityVsUnanimity:combo.filter(r=>r.majority!==r.unanimity).length,majorityVsFirstGate:combo.filter(r=>r.majority!==r.firstGate).length,scope:"E1 month-pillar convention and three-bit candidates; no claim historical vote rule; positive Sha offsets are descriptive, not uniquely identified"};
if(out.singleXun!==2||out.stride4!==4||out.coarse!==120||out.same!==21||out.majorityVsUnanimity!==3||out.majorityVsFirstGate!==1||!ex[0].rows.every(r=>r.same)||ex[1].rows.some(r=>r.same))throw Error("regression");
return out;
}
console.log(JSON.stringify(run(),null,2));
