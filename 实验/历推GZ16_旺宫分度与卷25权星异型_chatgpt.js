function gz16(){
const mod=(x,n)=>(x%n+n)%n,range=n=>Array.from({length:n},(_,i)=>i),A=["火","孛","木","金","土","月","水","炁","计","罗"],Z=["白羊","金牛","双子","巨蟹","狮子","处女","天秤","天蝎","射手","摩羯","水瓶","双鱼"],B="子丑寅卯辰巳午未申酉戌亥",stem="甲乙丙丁戊己庚辛壬癸",C=["土","木","火","日","金","水","月"],dom=["火","金","水","月","日","水","金","火","木","土","土","木"],ex={日:0,月:1,金:11,木:3,水:5,火:9,土:6,炁:11,孛:3,罗:8,计:5},greek={日:0,月:1,土:6,木:3,火:9,金:11,水:5},pairs=[["火","罗"],["木","炁"],["土","计"],["水","孛"],["金","月"]];
const exrows=Object.entries(ex).map(([s,z])=>({s,z:Z[z],b:B[mod(10-z,12)],dom:dom[z],degreeOwn:s===dom[z],tenIndex:A.indexOf(s)}));
const pairrows=pairs.map(([x,y])=>({x,y,ex:[Z[ex[x]],Z[ex[y]]],same:ex[x]===ex[y],dist:mod(ex[y]-ex[x],12),Aoffset:mod(A.indexOf(y)-A.indexOf(x),10)}));
const byZ=range(12).map(z=>Object.keys(ex).filter(s=>ex[s]===z));
const D=range(36).map(i=>C[(i+2)%7]); const decans=range(12).map(i=>({sign:Z[i],rulers:D.slice(i*3,i*3+3),dom:dom[i],match:D.slice(i*3,i*3+3).filter(s=>s===dom[i]).length}));
const counts={};for(const x of D)counts[x]=(counts[x]??0)+1;
const stemDecan=range(10).map(t=>({stem:stem[t],s:A[t],decans:D.filter((_,i)=>i%10===t),match:D.filter((x,i)=>i%10===t&&x===A[t]).length}));
let align=range(10).flatMap(k=>[1,-1].map(dir=>({k,dir,n:D.filter((x,i)=>A[mod(dir*i+k,10)]===x).length})));
const alt=["木","金","土","月","水","炁","?","罗","火","孛"],normalized=alt.map(s=>s==="?"?"计":s);
const shiftScores=range(10).map(k=>({k,known:alt.filter((x,i)=>x!=="?"&&x===A[(i+k)%10]).length,normalized:normalized.filter((x,i)=>x===A[(i+k)%10]).length}));
const differences=range(10).map(i=>({stem:stem[i],v1:A[(i+9)%10],v25:alt[i],v25Candidate:normalized[i],v1Fu:A[(i+2)%10]}));
const annual=new Set();for(let y=0;y<10;y++)for(let i=0;i<36;i++)annual.add(y+":"+D[i]);return {exrows,greekAgreement:Object.keys(greek).filter(s=>greek[s]===ex[s]).length,distinctEx:byZ.filter(s=>s.length).length,exClusters:byZ.map((s,z)=>({sign:Z[z],s})).filter(x=>x.s.length>1),exDominionOwn:exrows.filter(x=>x.degreeOwn).length,pairrows,counts,decans,decansDomAgreement:decans.reduce((a,x)=>a+x.match,0),stemDecan,alignMax:Math.max(...align.map(x=>x.n)),annualStemDecanStates:annual.size,shiftScores,differences,vol1QuanAgreement:alt.filter((s,i)=>s!=="?"&&s===A[(i+9)%10]).length,vol1FuAgreement:alt.filter((s,i)=>s!=="?"&&s===A[(i+2)%10]).length};
}
console.log(JSON.stringify(gz16(),null,2));
