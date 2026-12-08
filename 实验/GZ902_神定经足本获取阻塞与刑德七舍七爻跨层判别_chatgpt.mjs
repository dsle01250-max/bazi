function run(){
const mod=(x,n=12)=>(x%n+n)%n, branches="子丑寅卯辰巳午未申酉戌亥";
const forumD=[0,1,2,3,4,5,6,5,4,3,2,1],forumX=[6,5,4,3,2,1,0,1,2,3,4,5];
const wuD=[0,1,2,3,4,5,6,5,4,3,2,1],wuX=[6,5,4,3,2,1,0,1,2,3,4,5];
const fromYin=a=>Array.from({length:12},(_,i)=>a[mod(i-2)]);
const hanD=fromYin([1,2,3,4,5,6,5,4,3,2,1,0]),hanX=fromYin([5,4,3,2,1,0,1,2,3,4,5,6]);
const sixD=fromYin([2,3,4,5,6,5,6,5,4,3,2,1]),sixX=fromYin([1,2,3,4,5,5,5,4,3,2,1,1]);
const model=(d,x)=>({d,x,pairs:d.map((v,i)=>[v,x[i]]),eq:d.flatMap((v,i)=>v===x[i]?[branches[i]]:[]),sums:[...new Set(d.map((v,i)=>v+x[i]))],distinctPairs:new Set(d.map((v,i)=>[v,x[i]].join())).size});
const a=model(forumD,forumX),w=model(wuD,wuX),h=model(hanD,hanX),s=model(sixD,sixX);
const fit=(u,v)=>Array.from({length:12},(_,k)=>({k,fields:u.pairs.reduce((n,p,i)=>n+p.filter((z,j)=>z===v.pairs[mod(i+k)][j]).length,0),pairs:u.pairs.filter((p,i)=>p.join()===v.pairs[mod(i+k)].join()).length})).sort((a,b)=>b.fields-a.fields);
const transfer=(u,v)=>Array.from({length:12},(_,k)=>{let map=new Map(),conflicts=0;u.pairs.forEach((p,i)=>{let key=p.join(),val=v.pairs[mod(i+k)].join();if(map.has(key)&&map.get(key)!==val)conflicts++;else map.set(key,val)});return {k,conflicts,uniqueTargets:new Set(map.values()).size}});
const sixFit=fit(a,s),hanFit=fit(a,h),pairTransfer=transfer(a,s);
const hex=Array.from({length:12},(_,b)=>{let mask=b<6?(1<<(b+1))-1:63^((1<<(b-5))-1),ones=mask.toString(2).split("1").length-1;return {branch:branches[b],mask,ones,de:a.d[b],xing:a.x[b]}});
const groups=Object.fromEntries(Array.from({length:7},(_,n)=>[n,hex.filter(r=>r.ones===n).map(r=>({branch:r.branch,de:r.de}))]));
const checks=[fit(a,w)[0].fields===24,hanFit[0].fields===24&&hanFit[0].k===1,hanFit.filter(z=>z.fields===24).length===1,a.sums.join()==="6",s.eq.length===2&&a.eq.join()==="卯,酉",s.pairs.every(p=>p[0]-p[1]===0||p[0]-p[1]===1),a.distinctPairs===7&&s.distinctPairs===7,new Set(hex.map(r=>r.mask)).size===12,Object.values(groups).filter(g=>g.length===2&&g[0].de!==g[1].de).length===5,sixFit[0].fields<24];
if(!checks.every(Boolean))throw Error(JSON.stringify({checks,hanFit,sixFit,groups,s}));return {domain:"12 branch months; forum transcription unverified; Han data from Cheng 2016 transcribed table and editorial reconstruction; not actual calendar dates",models:{forum:a,wuxing:w,hanSeven:h,hanSix:s},hanFit,sixFit,pairTransfer,hex,groups,checks};
}
console.log(JSON.stringify(run(),null,2));
