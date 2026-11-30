function run(){
 const groups=["中孚 復 屯 謙 睽","升 臨 小過 蒙 益","漸 泰 需 隨 晉","解 大壯 豫 訟 蠱","革 夬 旅 師 比","小畜 乾 大有 家人 井","咸 姤 鼎 豐 渙","履 遯 恆 節 同人","損 否 巽 萃 大畜","賁 觀 歸妹 無妄 明夷","困 剝 艮 既濟 噬嗑","大過 坤 未濟 蹇 頤"].map(s=>s.split(" "));
 const g=groups.flat(),month=["丑","寅","卯","辰","巳","午","未","申","酉","戌","亥","子"];
 const human=[["癸",7,"庚",5,"己",18],["艮土",5,"丙",5,"甲",20],["甲",7,"乙",23],["乙",7,"壬",5,"戊",18],["戊",7,"庚",5,"丙",18],["丙",7,"丁",23],["丁",7,"甲",5,"己",18],["坤土",5,"壬",5,"庚",20],["庚",7,"辛",23],["辛",7,"丙",5,"戊",18],["戊",5,"甲",5,"壬",20],["壬",7,"癸",23]];
 const mod=(x,m)=>(x%m+m)%m,elems={甲:"木",乙:"木",丙:"火",丁:"火",戊:"土",己:"土",庚:"金",辛:"金",壬:"水",癸:"水",艮土:"土",坤土:"土"};
 let states=[],bound=[],counts={},confusion={both:0,onlyHuman:0,onlyCalendar:0,neither:0},matched=0;
 for(let i=0;i<12;i++){let j=0,a=human[i];for(let k=0;k<a.length;k+=2){let n=a[k+1],h=elems[a[k]];for(let d=j;d<j+n;d++){let x=mod(15+30*i+d,360),q=mod(x-45,360),s=q%90>=72?"土":["木","火","金","水"][Math.floor(q/90)];states.push({month:month[i],d,x,h,s,gua:g[Math.floor(x/6)]});counts[h]=(counts[h]||0)+1;if(s===h)matched++;confusion[h==="土"?(s==="土"?"both":"onlyHuman"):(s==="土"?"onlyCalendar":"neither")]++}j+=n;if(j<30)bound.push({month:month[i],d:j,x:mod(15+30*i+j,360)})}}
 const phase=Object.fromEntries([["gua",60],["halfGua",120],["hou",72],["qi",24]].map(([name,n])=>{let grid=Array.from({length:n},(_,k)=>360*k/n),hits=Array.from({length:360},(_,p)=>bound.filter(b=>grid.some(x=>mod(x+p,360)===b.x)).length);return [name,{zero:hits[0],best:Math.max(...hits),bestPhases:hits.map((v,i)=>v===Math.max(...hits)?i:-1).filter(i=>i>=0)}]}));
 let M=[],j1=[],j2=[];const A=487,extra=73,year=29220;
 for(let k=0;k<4;k++){let t=k*15*A;for(let i=0;i<15;i++)M.push({name:g[k*15+i],start:t+i*A,end:t+(i+1)*A});j1.push({name:["坎","震","離","兌"][k],start:t,end:t+extra});for(let i=0;i<15;i++)j1.push({name:g[k*15+i],start:t+extra+i*A,end:t+Math.min(extra+(i+1)*A,15*A)});for(let i=0;i<15;i++)j2.push({name:g[k*15+i],start:t+i*A,end:t+Math.min((i+1)*A,15*A-extra)});j2.push({name:["震","離","兌","坎"][k],start:t+15*A-extra,end:t+15*A})}
 const nameAt=(arr,t)=>arr.find(v=>v.start<=t&&t<v.end)?.name;
 let comp={j1same:0,j2same:0,bothSame:0,j1j2same:0};for(let t=0;t<year;t++){let a=nameAt(M,t),b=nameAt(j1,t),c=nameAt(j2,t);if(a===b)comp.j1same++;if(a===c)comp.j2same++;if(a===b&&a===c)comp.bothSame++;if(b===c)comp.j1j2same++}
 const soil=[27,117,207,297].map(x=>({x,offset:x%6,gua:Array.from({length:4},(_,i)=>g[mod(Math.floor(x/6)+i,60)]),lengths:[3,6,6,3]}));
 const guaStart=groups.flatMap((a,i)=>[0,6,12,15,18,24].map(d=>({x:i*30+d,name:a[d===15?2:Math.floor(d/6)],outer:d===15})));
 const moonMonths=groups.map((_,i)=>({month:month[i],gua:Array.from({length:6},(_,k)=>g[mod(i*5+2+k,60)])}));
 return {groups,unique:new Set(g).size,guaStart,soil,moonMonths,counts,confusion,matched,states,bound,phase,comp,year,j1,j2,normalizedY:360,actualY:28489/78,soilDays:28489/1560,soilOffsetDifference:28489/1560-18};
}
console.log(JSON.stringify(run(),null,2));
