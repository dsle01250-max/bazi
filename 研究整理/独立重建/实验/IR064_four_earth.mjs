// IR064: transcription of Kyoto University Gogyotaigi vol 2, lines 11–14.
// Each row explicitly keyed by branch; canonical order 子丑寅卯辰巳午未申酉戌亥.
const branches=[...'子丑寅卯辰巳午未申酉戌亥'],elements=[...'木火金水'],earth=[...'辰未戌丑'],mod=(a,n)=>(a%n+n)%n;
const normalStates='受 胎 養 生 沐 冠 臨 王 衰 病 死 葬'.split(' ');
const soilStates='受 受 胎 養 生 沐 冠 臨 王 衰病 死 葬'.split(' ');
const normalText=['申酉戌亥子丑寅卯辰巳午未','亥子丑寅卯辰巳午未申酉戌','寅卯辰巳午未申酉戌亥子丑','巳午未申酉戌亥子丑寅卯辰'];
const soilText=['申酉戌亥子丑寅卯辰巳午未','亥子丑寅卯辰巳午未申酉戌','寅卯辰巳午未申酉戌亥子丑','巳午未申酉戌亥子丑寅卯辰'];
const build=(text,states)=>Object.fromEntries([...text].map((b,i)=>[b,states[i]]));
const N=normalText.map(t=>build(t,normalStates)),E=soilText.map(t=>build(t,soilStates));
const shift=(r,d)=>Object.fromEntries(branches.map((b,i)=>[b,r[branches[mod(i-d,12)]]]));
const score=(a,b)=>branches.filter(k=>a[k]===b[k]).length;
const locate=(r,s)=>branches.filter(b=>r[b]===s);
const cv=earth.map((id,i)=>{const j=mod(i+1,4),pred=shift(E[j],-3),alternatives=Array.from({length:12},(_,d)=>({d,score:score(E[i],shift(E[j],d))}));return {id,training:earth[j],heldOutScore:score(E[i],pred),best:alternatives.filter(x=>x.score===Math.max(...alternatives.map(y=>y.score))).map(x=>x.d)}});
const correspond=earth.map((id,i)=>{const same=score(N[i],E[i]),rotations=Array.from({length:12},(_,d)=>({d,score:score(E[i],shift(N[i],d))}));return {id,element:elements[i],same,rotations,best:Math.max(...rotations.map(x=>x.score)),sameBranches:branches.filter(k=>N[i][k]===E[i][k]),normalPeak:locate(N[i],'王')[0],soilPeak:locate(E[i],'王')[0],soilBorn:locate(E[i],'生')[0],previousElementPeak:locate(N[mod(i-1,4)],'王')[0],soilBurial:locate(E[i],'葬')[0],normalBurial:locate(N[i],'葬')[0],followingSoil:earth[mod(i+1,4)]}});
const boundaries=earth.map((id,i)=>({id,previousSoil:E[mod(i-1,4)][id],currentSoil:E[i][id],nextSoil:E[mod(i+1,4)][id],oppositeSoil:E[mod(i+2,4)][id],previousElement:N[mod(i-1,4)][id],currentElement:N[i][id],nextElement:N[mod(i+1,4)][id],oppositeElement:N[mod(i+2,4)][id]}));
const matrix=branches.map(b=>({b,normal:N.map(r=>r[b]),soil:E.map(r=>r[b])}));
const offsets=Array.from({length:12},(_,i)=>i).map(d=>({d,matches:correspond.reduce((a,r)=>a+r.rotations[d].score,0)}));
const allocations=Array.from({length:11},(_,i)=>[i+1,11-i,18]);
const checks={rotatedHoldouts:cv.every(x=>x.heldOutScore===12&&x.best.join(',')==='9'),sameInputDifferentState:correspond.every(x=>x.same<12),pureRotationEquivalent:correspond.every(x=>x.best===12),sameBranchFive:correspond.every(x=>x.same===5),peakOneLater:correspond.every(x=>mod(branches.indexOf(x.soilPeak)-branches.indexOf(x.normalPeak),12)===1),birthAtPreviousPeak:correspond.every(x=>x.soilBorn===x.previousElementPeak),burialAtNextPeak:correspond.every(x=>x.soilBurial===x.followingSoil&&x.soilBurial===x.normalBurial),boundaryFourRoles:boundaries.every(x=>[x.previousSoil,x.currentSoil,x.nextSoil,x.oppositeSoil].join(',')==='葬,王,沐,胎'),boundaryOrdinaryRoles:boundaries.every(x=>[x.previousElement,x.currentElement,x.nextElement,x.oppositeElement].join(',')==='葬,衰,冠,養'),oneSoilStateSufficient:boundaries.every(x=>new Set([x.previousSoil,x.currentSoil,x.nextSoil,x.oppositeSoil]).size===1),uniqueHiddenStemAllocation:allocations.length===1};
console.log(JSON.stringify({scope:'transmitted table encoded; leave-one-row rotation is internal compression, not blind historical test; month labels not day allocations',cv,correspond,boundaries,matrix,offsets,allocations,checks},null,2));
