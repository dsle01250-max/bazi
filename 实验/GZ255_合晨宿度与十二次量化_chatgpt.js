const P=562120,F=1539,mod=(x,n)=>((x%n)+n)%n;
const names="牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕 斗".split(" ");
const w=[8,12,10,17,16,9,16,12,14,11,16,2,9,33,4,15,7,18,18,17,12,9,15,5,5,18,11,26];let pos=0;const starts={};for(let i=0;i<28;i++){starts[names[i]]=pos;pos+=w[i]*F+(names[i]==="斗"?385:0)}
const points=[["星纪","斗",12,"牛",1],["玄枵","女",8,"危",1],["娵訾","危",16,"室",14],["降娄","奎",5,"娄",4],["大梁","胃",7,"昴",8],["实沈","毕",12,"井",1],["鹑首","井",16,"井",31],["鹑火","柳",9,"张",3],["鹑尾","张",18,"翼",15],["寿星","轸",12,"角",10],["大火","氐",5,"房",5],["析木","尾",10,"箕",7]];
const at=(s,d)=>mod(starts[s]+(d-1)*F,P);
const b=points.map((p,i)=>{let a=at(p[1],p[2]),c=at(p[3],p[4]);return {name:p[0],start:a/F,center:c/F,startError:(mod(a-(2*i-1)*P/24+P/2,P)-P/2)/F,centerError:(mod(c-i*P/12+P/2,P)-P/2)/F,startFloorMatch:a===Math.floor(mod((2*i-1)*P,24*P)/(24*F))*F,centerFloorMatch:c===Math.floor(i*P/(12*F))*F}});
for(let i=0;i<12;i++)b[i].width=mod(at(points[(i+1)%12][1],points[(i+1)%12][2])-at(points[i][1],points[i][2]),P)/F;
const starts2=points.map((p,i)=>({i,t:at(p[1],p[2])})).sort((a,b)=>a.t-b.t);function classify(x){let i=starts2.findLastIndex(a=>a.t<=x);return starts2[i<0?11:i].i}
let sameJ=0,sameC=0,ind=0,midnight=0,moon=0,rhist={},hh=Array(12).fill(0),pair={},mismatch=[];
for(let m=0;m<57105;m++){let n=m*2392,d=Math.floor(n/81),r=n%81,A=mod(d*F+19*r,P),S=mod(A-19*r,P),M=mod(A-254*r,P);if(A===mod(n*19,P))ind++;if(S===mod(d*F,P))midnight++;if(M===mod(d*254*81,P))moon++;rhist[r]=(rhist[r]||0)+1;hh[Math.floor(12*r/81)]++;let a=classify(A),j=Math.floor(mod(24*A+P,24*P)/(2*P)),c=Math.floor(12*A/P);if(a===j)sameJ++;if(a===c)sameC++;let key=mod(j-a,12);pair[key]=(pair[key]||0)+1;if(a!==j&&mismatch.length<8)mismatch.push({m,a,j,A:A/F})}
const result={sum:pos,b,ind,midnight,moon,rUnique:Object.keys(rhist).length,rCounts:[Math.min(...Object.values(rhist)),Math.max(...Object.values(rhist))],hh,sameJ,sameC,pair,mismatch,obsError:(26+385/1539)-21.25,delta:254/19-1,phaseUnique:235,repeat:243};
console.log(JSON.stringify(result,null,2));