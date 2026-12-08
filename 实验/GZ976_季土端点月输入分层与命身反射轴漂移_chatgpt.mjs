// GZ976 independent delta from frozen GZ354/GZ975.
import fs from 'node:fs';
const calc = function(old,soil){
const checks=[],check=(n,v)=>{if(!v)throw Error(n);checks.push(n)},mod=(a,b=12)=>(a%b+b)%b,month=n=>mod(n-1)+1,Y=BigInt(old.Y),Q=10n*Y;
const points=soil.rows.flatMap((x,i)=>["start","end"].map((edge,e)=>{let t=(9n+30n*BigInt(i)+6n*BigInt(e))*Y,nJ=month(11+Number((t+Q/2n)/Q)),nQ=month(11+Number(t/Q)),J=mod(-nQ),a=x[edge],eZ=month(a.exact.name+Number(a.exact.leap)),cZ=month(a.civil.name+Number(a.civil.leap));return {i,year:x.year,s:x.s,edge,nJ,nQ,J,exact:a.exact,civil:a.civil,eZ,cZ,deltaE:mod(eZ-nJ),deltaC:mod(cZ-nJ),axes:{exact:mod(5+eZ-nJ),civil:mod(5+cZ-nJ)},baziMonthCandidates:{jie:nJ,qi:nQ,exact:a.exact.name,civil:a.civil.name}}}));
const hist=xs=>{let h={};for(let x of xs)h[x]=(h[x]||0)+1;return h};
const hours=points.flatMap(p=>Array.from({length:12},(_,h)=>{const B=mod(4-p.nJ-h),S=mod(p.eZ+1+h),Z=mod(p.eZ+1-h),L=mod(p.J+3-h);return {sameB:L===B,axis:mod(B+S)===p.axes.exact,sameAxis:mod(B+S)===5,zDiff:mod(S-Z)===mod(2*h),qiB:mod(4-p.nQ-h),B,L}}));
const windows=soil.rows.map((x,i)=>{let a=points[2*i],b=points[2*i+1];return {i,year:x.year,s:x.s,jieStep:mod(b.nJ-a.nJ),qiStep:mod(b.nQ-a.nQ),exactStep:mod(b.eZ-a.eZ),civilStep:mod(b.cZ-a.cZ),exactCross:x.exactCross,civilCross:x.civilCross,exactRepeated:x.exactRepeatedName,civilRepeated:x.civilRepeatedName,exactLeapExit:a.exact.leap&&!b.exact.leap&&x.exactCross,civilLeapExit:a.civil.leap&&!b.civil.leap&&x.civilCross};});
const collisions=Array.from({length:12},(_,i)=>{let m=i+1;return {m,leapEffective:month(m+1),nextNormal:month(m+1)}});
check("480 frozen endpoints",points.length===480);
check("endpoints lie after jie before qi",points.every(p=>mod(p.nJ-p.nQ)===1));
check("all 5760 formal hours match conditional Bazi jie and Liuren egg address",hours.every(x=>x.sameB));
check("using qi month directly produces one-step offset",hours.every(x=>mod(x.qiB-x.L)===1));
check("shifted reflection axis exact all hours",hours.every(x=>x.axis&&x.zDiff));
check("same-month fixed reflection not universal",hours.some(x=>!x.sameAxis));
check("all solar address increments one in window",windows.every(x=>x.jieStep===1&&x.qiStep===1));
check("all repeated-name leap entrances move Ziwei effective month by one",windows.every(x=>(!x.exactRepeated||x.exactStep===1)&&(!x.civilRepeated||x.civilStep===1)));
check("all leap exits collide in effective month",windows.every(x=>(!x.exactLeapExit||x.exactStep===0)&&(!x.civilLeapExit||x.civilStep===0)));
check("next-month encoding noninjective across leap and normal",collisions.every(x=>x.leapEffective===x.nextNormal));
return {round:"GZ976",scope:"GZ975 mean-qi conditional endpoints, GZ500 formulas, 12 synthetic hours per endpoint, no historical charts or new 1987 ephemeris. Jie/Qi anchors at 15/30 ideal normalized days; end included as point at next jie. Ziwei next-month rule scoped to life/body; Bazi month candidate not textually adjudicated.",checks,summary:{axisExact:hist(points.map(x=>x.axes.exact)),axisCivil:hist(points.map(x=>x.axes.civil)),effectiveJieExact:points.filter(x=>x.eZ===x.nJ).length,effectiveJieCivil:points.filter(x=>x.cZ===x.nJ).length,exactStep:hist(windows.map(x=>x.exactStep)),civilStep:hist(windows.map(x=>x.civilStep)),exactLeapExit:windows.filter(x=>x.exactLeapExit).length,civilLeapExit:windows.filter(x=>x.civilLeapExit).length,exactVsCivilEffective:points.filter(x=>x.eZ!==x.cZ).length,hours:hours.length},points,windows,collisions};};
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
console.log(JSON.stringify(calc(read('实验/历推GZ354_实际输出_chatgpt.json'),read('原始证据/GZ975_明天历闰限精确门控与季土月名信息损失实际输出_chatgpt.json')),null,2));
