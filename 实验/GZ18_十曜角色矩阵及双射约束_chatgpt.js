const A="火孛木金土月水炁计罗",R="禄暗福耗荫贵刑印囚权",S="甲乙丙丁戊己庚辛壬癸";
const rows=["禄权囚印刑贵荫耗福暗","暗禄权囚印刑贵荫耗福","福暗禄权囚荫刑贵印耗","耗福暗禄权囚印刑贵荫","荫耗福暗禄权囚印刑贵","贵印耗福暗禄权囚荫刑","刑贵荫耗福暗禄权囚印","荫刑贵印耗权暗禄福囚","囚荫刑?印耗权暗禄福","权囚印刑贵荫耗福暗禄"];
const swap=(r,a,b)=>r===a?b:r===b?a:r;let flags=[],errors=[];
for(let p=0;p<10;p++){let scores=[];for(let m=0;m<4;m++){let n=0;for(let s=0;s<10;s++){let r=R[(p-s+10)%10];if(m&1)r=swap(r,"荫","印");if(m&2)r=swap(r,"福","权");n+=r===rows[p][s];if(m===0&&r!==rows[p][s])errors.push([A[p],S[s],r,rows[p][s]]);}scores.push(n)}let max=Math.max(...scores);flags.push([A[p],scores.indexOf(max),scores]);}
const complete=rows.map((r,p)=>p===8?r.replace("?","贵"):r);
const columns=Array.from({length:10},(_,s)=>{let a=complete.map(r=>r[s]);return {stem:S[s],distinct:new Set(a).size,missing:[...R].filter(r=>!a.includes(r)),duplicate:[...R].filter(r=>a.filter(x=>x===r).length>1)}});
const global=Array.from({length:4},(_,m)=>flags.reduce((sum,f)=>sum+f[2][m],0));
console.log(JSON.stringify({A,R,rows,flags,errors,global,columns,minimumColumnEdits:columns.reduce((a,c)=>a+10-c.distinct,0),conditionalRowBijection:complete.filter(r=>new Set(r).size===10).length},null,2));
