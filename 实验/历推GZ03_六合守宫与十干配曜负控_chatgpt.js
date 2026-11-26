// GZ03: V8 core executed in two blocks. Consolidated CLI not independently run.
const B=[..."子丑寅卯辰巳午未申酉戌亥"],S=[..."甲乙丙丁戊己庚辛壬癸"],A=[..."火孛木金土月水炁计罗"],Z=[..."火金水月日水金火木土土木"],D=[..."土土木火金水日月水金火木"],E=[..."水土木木土火火土金金土水"],L=[2,3,5,6,5,6,8,9,11,0],mod=(x,m)=>((x%m)+m)%m;
const norm={火:"火",孛:"水",木:"木",金:"金",土:"土",月:"月",水:"水",炁:"木",计:"土",罗:"火",日:"日"};
const out=B.map((b,i)=>[b,mod(10-i,12),Z[mod(10-i,12)],D[i],B[mod(1-i,12)],E[i]]);
const pair=Array.from({length:12},(_,i)=>[i,mod(1-i,12)]).filter(([i,j])=>i<j);
let shifts=[];for(const a of [1,-1])for(let k=0;k<12;k++){let pred=L.map(b=>D[mod(a*b+k,12)]);shifts.push({a,k,exact:pred.filter((x,i)=>x===A[i]).length,family:pred.filter((x,i)=>x===norm[A[i]]).length})}
const F=(y,b)=>mod(2*y+2+mod(b-2,12),10);
const pairMonth=pair.map(([i,j])=>({pair:B[i]+B[j],sameRuler:D[i]===D[j],fiveComb:Array.from({length:10},(_,y)=>mod(F(y,i)-F(y,j),10)===5).filter(Boolean).length,stemDiff:mod(F(0,j)-F(0,i),10)}));
const reflect=Array.from({length:12},(_,k)=>({k,exact:D.filter((p,i)=>p===D[mod(k-i,12)]).length}));
const tang=[..."日水金火木土土木火金水月"],indian=[..."火金水月日水金火木土土木"];
const build=[2,3,4,5,6,7,8,9,10,11,0,1],meet=[11,10,9,8,7,6,5,4,3,2,1,0];
const physical=A.filter(x=>[..."木火土金水"].includes(x)),seqs={weekday:[..."火水木金土"],sphere:[..."土木火金水"],solarHalf:[..."水金火木土"]};
const compare=(s)=>{let a=[];for(const d of [1,-1])for(let k=0;k<5;k++)a.push(physical.filter((v,i)=>v===s[mod(d*i+k,5)]).length);return a};
console.log(JSON.stringify({out,greekMatches:out.filter(x=>x[2]===x[3]).length,tangMatches:B.filter((_,b)=>D[b]===tang[mod(10-b-4,12)]).length,indianMatches:B.filter((_,b)=>D[b]===indian[mod(10-b,12)]).length,monthPair:build.filter((b,i)=>mod(1-b,12)===meet[i]).length,pair:pair.map(([i,j])=>[B[i]+B[j],D[i],D[j]]),branchElemMatches:B.filter((_,i)=>D[i]===E[i]),lu:S.map((s,i)=>[s,B[L[i]],D[L[i]],A[i],norm[A[i]]]),shifts,reflect,pairMonth,physical:physical.join(""),seqs:Object.fromEntries(Object.entries(seqs).map(([k,s])=>[k,{seq:s.join(""),scores:compare(s),max:Math.max(...compare(s))}]))},null,2));
