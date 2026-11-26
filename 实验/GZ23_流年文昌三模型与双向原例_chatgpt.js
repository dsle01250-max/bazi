const S="甲乙丙丁戊己庚辛壬癸",A="火孛木金土月水炁计罗",Z="月土火木水计日月罗炁金孛",L=[2,3,5,6,5,6,8,9,11,0],R="禄暗福耗荫贵刑印囚权";
const w=L.map((b,t)=>{const j=(b+3)%12,h=(2*(t%5)+2+(j-2+12)%12)%10;return A[h]+Z[j]});
const obs=[[0,8,"福"],[1,6,"贵"],[2,9,"耗"],[5,7,"囚"],[7,3,"荫"],[8,0,"囚"],[9,2,"印"]];
const fwd=[[0,8,"囚"],[8,0,"福"],[2,9,"印"],[9,2,"耗"],[3,7,"荫"],[5,7,"福"],[6,1,"贵"],[7,5,"囚"],[4,9,"贵"]];
const models=["stem","branch","either"].map(mode=>{const pairs=[];for(let s=0;s<10;s++)for(let t=0;t<10;t++)if((mode==="stem"?w[t][0]:mode==="branch"?w[t][1]:w[t]).includes(A[s]))pairs.push([s,t]);return {mode,count:pairs.length,positives:obs.filter(([s,t])=>pairs.some(p=>p[0]===s&&p[1]===t)).length,excluded:pairs.filter(([s])=>[3,4,6].includes(s)).map(([s,t])=>S[s]+S[t]),pairs:pairs.map(([s,t])=>S[s]+S[t]+R[(s-t+10)%10]),extra:pairs.filter(([s,t])=>!obs.some(p=>p[0]===s&&p[1]===t)).map(([s,t])=>S[s]+S[t])}});
const fw=fwd.map(([t,s,r])=>({birth:S[t],flow:S[s],branch:w[t][1],expected:A[s],role:R[(s-t+10)%10],observed:r,match:w[t][1]===A[s]&&R[(s-t+10)%10]===r}));
console.log(JSON.stringify({w,models,fw,forwardMatches:fw.filter(p=>p.match).length,reverseRoles:obs.map(([s,t,r])=>R[(s-t+10)%10]===r),lateVariant:{birth:"辛",flow:"丁",observed:"印",predicted:"荫"}},null,2));
