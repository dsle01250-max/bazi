const calc=()=>{
 const mod=(a,b)=>(a%b+b)%b;
 function j(y,m,d,greg=false){let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)+(greg?-Math.floor(Y/100)+Math.floor(Y/400)-32045:-32083)}
 const xs=[..."虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女"],w=[..."日月火水木金土"],s=[..."甲乙丙丁戊己庚辛壬癸"],b=[..."子丑寅卯辰巳午未申酉戌亥"];
 const J=j(930,10,3);
 let rows=[[930,10,3,false],[930,10,3,true],[660,2,18,false],[660,2,18,true],[660,2,16,false],[657,3,20,false],[870,4,28,false],[975,1,25,false]].map(([y,m,d,greg])=>{let a=j(y,m,d,greg),n=mod(a-251,420);return {y,m,d,greg,J:a,n,g:s[n%10]+b[n%12],x:xs[n%28],w:w[n%7],D:J-a}});
 const vals=[22073,15873,98845,98847,6200];
 return {rows,counts:vals.map(v=>({v,r60:mod(v,60),r28:mod(v,28),r7:mod(v,7),r420:mod(v,420)})),backCalculatedJ:J-22073,recordElapsed:j(975,1,25)-J,elapsedError:j(975,1,25)-J-15873,impliedPeriod:6200/225,modernPeriodResidual:6200-225*27.55455,moonLabels:{qiyuan:"房",sutra9black9:"翼",sutra9white9:"辟",modern:"女"}};
};
console.log(JSON.stringify(calc(),null,2));
