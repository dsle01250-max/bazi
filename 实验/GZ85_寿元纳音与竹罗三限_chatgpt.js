// run with Node
function run(){
 const mod=(x,n)=>(x%n+n)%n,F="火孛木金土月水炁計羅",bs="子丑寅卯辰巳午未申酉戌亥",ref="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水";
 const N=(s,b)=>({1:"土",3:"火",5:"水",7:"金",9:"木"})[1+mod([6,7,4,5,2,3][b%6]-s,10)];
 let natal={counts:{},Fsame:0,group:new Map(),match:0};
 for(let i=0;i<60;i++){let s=i%10,b=i%12,n=N(s,b);natal.match+=+(n===ref[Math.floor(i/2)]);natal.counts[n]=(natal.counts[n]||0)+1;natal.Fsame+=+(n===F[s]);let k=n+F[s];natal.group.set(k,(natal.group.get(k)||0)+1)}
 let base=["土水木","金月火","日木土","金火月"],swap=x=>x[1]+x[0]+x[2],d=base.map(s=>[s,swap(s)]),dacheng=[["土水木","水土木"],["金月火","月金火"],["日木土","木日土"],["金火月","火金月"]],prose=[["土水木","水土木"],["金月火","月金火"],["日水土","水日土"],["金火月","火金月"]],guolao=["土水木","金月火","日木土","火金月"];
 let score=Object.fromEntries([["dachengVerse",dacheng],["dachengProse",prose]].map(([name,t])=>[name,{rows:t.reduce((n,r,i)=>n+r.reduce((s,x,j)=>s+(x===d[i][j]),0),0),cells:t.reduce((n,r,i)=>n+r.reduce((s,x,j)=>s+[...x].filter((c,k)=>c===d[i][j][k]).length,0),0)}]));
 let input={yearGroup:0,palaceGroup:1,observed:"月金火",byYear:d[0][1],byPalace:d[1][1]};
 let durations={日:28,火:28,月:24,水:24,木:30,金:26,土:26},steps={日:2,火:2,月:1,水:1,木:3,金:4,土:5};
 let totals=d.map(row=>row.map(s=>[...s].reduce((n,x)=>n+durations[x],0)));
 const obs=[[2,"午"],[12,"辰"],[22,"寅"],[23,"卯"],[24,"辰"],[25,"巳"],[26,"午"],[27,"未"],[28,"申"],[29,"酉"],[33,"亥"],[43,"申"],[53,"巳"],[65,"丑"],[75,"申"],[85,"卯"],[86,"辰"],[87,"巳"],[88,"午"],[89,"未"],[90,"申"]];
 const phases=[{a:2,p:6,star:"日"},{a:33,p:11,star:"木"},{a:65,p:1,star:"土"}];
 const pred=a=>{const z=phases.filter(p=>p.a<=a).at(-1),t=a-z.a,k=steps[z.star];if(t>=durations[z.star])return null;if(t%10===0)return bs[mod(z.p-k*Math.floor(t/10),12)];if(t>=20)return bs[mod(z.p-2*k+t-20,12)];return null};
 return {nayin:{match:natal.match,counts:natal.counts,coincidence:natal.Fsame,distinctPairs:natal.group.size},score,input,totals,guolaoDay:guolao.filter((s,i)=>s===base[i]).length,anchors:obs.map(([a,x])=>({a,raw:x,pred:pred(a)})),anchorMatch:obs.filter(([a,x])=>x===pred(a)).length,nominalTotal:84,span:89,gaps:[3,2]};
}
console.log(JSON.stringify(run(),null,2));
