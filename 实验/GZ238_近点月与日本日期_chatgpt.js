const calc=()=>{
 const mod=(a,b)=>(a%b+b)%b;
 function j(y,m,d,greg=false){const a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)+(greg?-Math.floor(Y/100)+Math.floor(Y/400)-32045:-32083)}
 const xs=[..."虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女"],w=[..."日月火水木金土"],s=[..."甲乙丙丁戊己庚辛壬癸"],b=[..."子丑寅卯辰巳午未申酉戌亥"];
 const rows=[];for(let greg of [false,true])for(let d=14;d<=16;d++){const J=j(1113,1,d,greg),n=mod(J-251,420);rows.push({greg,d,J,n,g:s[n%10]+b[n%12],x:xs[n%28],w:w[n%7],diff16:J-j(660,2,16),diff18:J-j(660,2,18),inclusive16:J-j(660,2,16)+1})}
 const numerator=6701279,denominator=3040*80,k=225;
 const g=44,wd=3,x=23,n=g+60*mod(2*(wd-g),7);
 return {rows,period:{numerator,denominator,reconstructed:27*denominator+1685*80+79,days:numerator/denominator,product:k*numerator/denominator,residualNumerator:6200*denominator-k*numerator,residual: (6200*denominator-k*numerator)/denominator},frozenTriple:{g,wd,x,gMod4:g%4,xMod4:x%4,xMod7:x%7,fromGanZhiWeek:n,expectedLodge:xs[n%28]},moonTable:{black9:"翼",white9:"壁"}};
};
console.log(JSON.stringify(calc(),null,2));
