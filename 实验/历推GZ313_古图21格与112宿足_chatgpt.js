// Actual V8 experiment; independent Node CLI not run.
function experiment(){
 const A=[1,8,3,4,9,2,7,6],names=["冬至","立春","春分","立夏","夏至","立秋","秋分","立冬"],mod=(x,n)=>(x%n+n)%n,P=(a,d)=>1+mod(a+d-2,9),rev=(a,d)=>1+mod(a-d,9);
 const topFirst=[[6,2,4],[2,7,9],[1,6,8],[5,1,3],[3,8,1],[7,3,5],[8,4,6]];
 const samples=topFirst.flatMap((row,i)=>row.map((d,j)=>({term:i+1,p:[4,9,2][j],d})));
 const errors=[[0,9,16,18],[0,7,24,34],[1,1,13,3],[1,2,23,22],[2,3,31,37],[4,2,34,39],[4,8,42,45],[4,9,33,28],[4,9,42,37],[4,5,11,15],[4,5,20,24],[4,5,29,33],[4,5,38,42]].map(([i,p,raw,corrected])=>({term:i,p,raw,corrected,rawPred:P(A[i],raw),correctedPred:P(A[i],corrected)}));
 const score=(f)=>samples.filter(r=>f(A[r.term],r.d)===r.p).length;
 const N=["Krittika","Rohini","Mrigashira","Ardra","Punarvasu","Pushya","Ashlesha","Magha","Purva Phalguni","Uttara Phalguni","Hasta","Chitra","Swati","Vishakha","Anuradha","Jyeshtha","Mula","Purva Ashadha","Uttara Ashadha","Abhijit","Shravana","Dhanishtha","Shatabhisha","Purva Bhadrapada","Uttara Bhadrapada","Revati","Ashvini","Bharani"];
 const map=(i,j)=>[mod(Math.floor(i/7)+2,4)*7+6-i%7,3-j];
 const rows=Array.from({length:112},(_,t)=>{let i=Math.floor(t/4),j=t%4,[k,l]=map(i,j),back=map(k,l);return {i,j,n:N[i],to:k,pada:l,target:N[k],back:back[0]===i&&back[1]===j,halfTurnMansion:k===mod(i+14,28),halfTurnFull:k===mod(i+14,28)&&l===j}});
 return {china:{topFirst,samples,anchored:score(P),fixed:score((a,d)=>P(1,d)),reverse:score(rev),errors,rawMatches:errors.filter(r=>r.rawPred===r.p).length,correctedMatches:errors.filter(r=>r.correctedPred===r.p).length,day46:Array.from({length:8},(_,i)=>({term:names[i],first:P(A[i],1),day46:P(A[i],46)}))},india:{rows,unique:new Set(rows.map(r=>r.to+"|"+r.pada)).size,involution:rows.filter(r=>r.back).length,halfTurnMansion:rows.filter(r=>r.halfTurnMansion).length,halfTurnFull:rows.filter(r=>r.halfTurnFull).length,example:rows[0],note:"Modern discrete square-perimeter reconstruction, not whole historical grid verified; source textbook example Krittika first -> Shravana last, padas complementary."}}
}
console.log(JSON.stringify(experiment(),null,2));
