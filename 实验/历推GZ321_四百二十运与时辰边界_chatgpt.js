function run(){
 const mod=(x,m)=>(x%m+m)%m,name=n=>"甲乙丙丁戊己庚辛壬癸"[mod(n,10)]+"子丑寅卯辰巳午未申酉戌亥"[mod(n,12)];
 const intervals=[];let ticks=0;
 for(let g=0;g<60;g++){for(let j=0;j<6;j++){intervals.push({g,kind:"regular",start:ticks,end:ticks+4320});ticks+=4320}intervals.push({g,kind:"remainder",start:ticks,end:ticks+378});ticks+=378}
 const regular=intervals.filter(x=>x.kind==="regular"),extras=intervals.filter(x=>x.kind==="remainder"),starts=new Set(regular.map(x=>Math.floor(x.start/4320))),skips=Array.from({length:365},(_,i)=>i).filter(i=>!starts.has(i));
 const hour=(t,left=false)=>name(Math.floor((t-(left?1:0))/360));
 const six=["丁丑","庚寅","癸卯","丙辰","己巳"].map((src,i)=>({n:6*(i+1),src,right:hour((i+1)*(6*4320+378)),left:hour((i+1)*(6*4320+378),true)}));
 const year=[{n:1,src:"丙寅"},{n:5,src:"己卯"},{n:10,src:"甲午"},{n:15,src:"己酉"},{n:20,src:"甲子"},{n:40,src:"甲子"},...["壬午","庚子","戊午","丙子","甲午","壬子","庚午","戊子","丙午","甲子"].map((src,i)=>({n:6*(i+1),src}))].map(({n,src})=>({n,src,right:hour(ticks*n),left:hour(ticks*n,true)}));
 const match=x=>({right:x.filter(z=>z.src===z.right).length,left:x.filter(z=>z.src===z.left).length,total:x.length});
 let annual=[];for(let n=0;n<29;n++){let day=Math.floor(n*ticks/4320);annual.push({n,day,weekday:day%7,quarter:mod(n*ticks,4320)/4320,event420:mod(420*n,420)})}
 let cycle={};for(let n=1;n<=31920;n++){let day=n*ticks/4320;if(Number.isInteger(day)){if(day%7===0&&!cycle.week)cycle.week=n;if(day%420===0&&!cycle.dayWeek)cycle.dayWeek=n;if(day%420===0&&n%60===0&&!cycle.yearDayWeek)cycle.yearDayWeek=n;if(day%420===0&&n%60===0&&n%19===0&&!cycle.withChapter)cycle.withChapter=n;}}
 return {ticks,days:ticks/4320,regular:regular.length,extras:extras.length,skips,firstExtraStart:extras[0].start/4320,firstExtraDuration:378/4320,regularStarts:starts.size,group7:extras.every((x,i)=>x.g===i&&intervals[7*i+6].kind==="remainder"),distinctDayWeekAtEventStarts:new Set(intervals.map(x=>Math.floor(x.start/4320)%420)).size,weekdayOfFirst7Groups:extras.slice(0,7).map(x=>Math.floor(x.start/4320)%7),six,year,matchSix:match(six),matchYear:match(year),annual,cycle};
}
console.log(JSON.stringify(run(),null,2));
