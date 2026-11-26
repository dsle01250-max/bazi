function gz12(){
 const p=x=>((x-1)%9+9)%9+1,mod=(x,n)=>(x%n+n)%n;
 const obs=[[2,1],[3,9],[4,8],[5,7],[6,6],[7,5],[8,4],[9,3],[1,2],[2,1],[2,9],[4,8],[5,7],[6,6],[7,5],[8,4],[9,3],[1,2],[2,1],[3,1],[4,8],[5,7],[6,6],[7,5],[8,4],[9,3],[1,2],[2,1],[3,9],[5,7],[5,7],[6,6],[7,5],[8,4],[9,3],[1,2],[2,1],[3,9],[4,8],[5,7],[6,6],[7,5],[8,4],[9,3],[1,2],[2,1],[3,9],[4,8],[5,7],[6,6],[7,5],[8,4],[9,3],[1,2],[2,1],[3,9],[4,8],[5,7],[6,6],[7,5]];
 const q=y=>mod(y-4,60),R=y=>[p(7-q(y)),p(5+q(y))],C=y=>[p(7-(y-964)),p(5+(y-964))],modern=y=>[p(1-(y-1864)),p(5+(y-1864))];
 const data=obs.map((o,i)=>({age:i+1,y:978-i,q:q(978-i),o,R:R(978-i),C:C(978-i),modern:modern(978-i)}));
 function score(k,ds=data){return {fields:ds.reduce((a,d)=>a+d.o.filter((v,i)=>v===d[k][i]).length,0),pairs:ds.filter(d=>d.o.every((v,i)=>v===d[k][i])).length,errors:ds.filter(d=>d.o.some((v,i)=>v!==d[k][i])).map(d=>[d.y,d.o,d[k]])}}
 const month=(y,m)=>p(8-12*(y-4)-(m-1));
 const year=y=>p(1-(y-1864));
 const nayin="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水".split("");
 const n=y=>nayin[Math.floor(q(y)/2)];
 const rawN="土水水火火金金土土木木火火金金水水木木火火土土水水木木金金土土水水火火金金土土木木火火金金水水木木火火土土木木木木金金土".split("");
 const nd=data.map((d,i)=>({year:d.y,obs:rawN[i],expect:n(d.y)}));
 const state=new Set(),byN={};for(let y=784;y<964;y++){let z=n(y),a=year(y);state.add(z+":"+a);(byN[z]??=new Set()).add(a)}
 const E=["水","土","木","木","土","金","金","土","火"];
 let equal=0;for(let y=784;y<964;y++)if(n(y)===E[year(y)-1])equal++;
 return {n:data.length,continuous:score("C"),reset:score("R"),modern:score("modern"),split:{before964:{c:score("C",data.filter(d=>d.y<964)).fields,r:score("R",data.filter(d=>d.y<964)).fields,n:data.filter(d=>d.y<964).length},from964:{c:score("C",data.filter(d=>d.y>=964)).fields,r:score("R",data.filter(d=>d.y>=964)).fields}},keyYears:[924,978,982,986].map(y=>({y,R:R(y),C:C(y),year:year(y),month1:month(y,1)})),monthFirstDistinct:[...new Set(Array.from({length:60},(_,i)=>month(784+i,1)))],nayinLength:rawN.length,nayinScore:nd.filter(x=>x.obs===x.expect).length,nayinErrors:nd.filter(x=>x.obs!==x.expect),nayinYearPalaceStates:state.size,palacesPerNayin:Object.fromEntries(Object.entries(byN).map(([k,v])=>[k,v.size])),sameNayinPalaceElement:equal,rows:data,rawNayin:nd};
}
console.log(JSON.stringify(gz12(),null,2));
