function gz13(){
const mod=(x,n)=>(x%n+n)%n, range=n=>Array.from({length:n},(_,i)=>i),gcd=(a,b)=>b?gcd(b,a%b):a;
const A=["火","孛","木","金","土","月","水","炁","计","罗"], J=["罗","土","水","金","日","火","计","月","木"], V=["计","金","日","月","火","罗","木","土","水"], W=["日","月","火","水","木","金","土"], C=["土","木","火","日","金","水","月"], J7=J.filter(x=>W.includes(x)), commonA=A.filter(x=>J.includes(x)), commonJ=J.filter(x=>A.includes(x));
const fit=(src,target)=>{let n=src.length,ans=[];for(let a=1;a<n;a++)if(gcd(a,n)===1)for(let b=0;b<n;b++){let matches=range(n).filter(i=>src[mod(a*i+b,n)]===target[i]).length;ans.push({a,b,matches})}let max=Math.max(...ans.map(r=>r.matches));let di=ans.filter(r=>r.a===1||r.a===n-1);return {n,tests:ans.length,best:max,bestModels:ans.filter(r=>r.matches===max),dihedralMax:Math.max(...di.map(r=>r.matches)),dihedralTests:di.length}}
const ages=J.map((s,i)=>({s,age:range(11).map(k=>i+1+9*k).filter(a=>!(s==="计"&&a===70))}));
let raw=ages.flatMap(x=>x.age.map(a=>[a,x.s])),observed=raw.filter(([a,s])=>J[mod(a-1,9)]===s).length;
const pairCount=new Set(),stemToAge=new Map(),qToAge=new Map();for(let a=1;a<=180;a++){let q=mod(a-1,60),stem=q%10,s=J[mod(a-1,9)];pairCount.add(stem+":"+s);if(!stemToAge.has(stem))stemToAge.set(stem,new Set());stemToAge.get(stem).add(s);if(!qToAge.has(q))qToAge.set(q,new Set());qToAge.get(q).add(s)}
const P=["水","土","木","木","土","金","金","土","火"],fiveMatches=J.map((s,i)=>({s,i:i+1,element:P[i],same: s===P[i]})).filter(x=>W.includes(x.s)&&!["日","月"].includes(x.s));
const durations=[7,20,6,10,7,18,16,19,17];let seq=V.flatMap((s,i)=>Array(durations[i]).fill(s)),matches=[];for(let shift=0;shift<120;shift++)matches.push(range(360).filter(t=>J[t%9]===seq[(t+shift)%120]).length);
return {J,J7,commonA,commonJ,rawAges:raw.length,rawAgesMatch:observed,missing:range(99).map(i=>i+1).filter(a=>!raw.some(x=>x[0]===a)),modernJapan:9,anchors:[{age:5,s:"日",pred:J[4]},{age:64,s:"罗",pred:J[63%9]}],Vfit:fit(V,J),weekFit:fit(W,J7),sphereFit:fit(C,J7),Afit:fit(commonA,commonJ),sameFiveElement:fiveMatches,stemAgePairs:pairCount.size,stemToAge:[...new Set([...stemToAge.values()].map(s=>s.size))],qToAge:[...new Set([...qToAge.values()].map(s=>s.size))],cycleAgeYear:180,Vperiod:seq.length,idealIndian360:{min:Math.min(...matches),max:Math.max(...matches),shifts:120,base:matches[0]}};
}
console.log(JSON.stringify(gz13(),null,2));
