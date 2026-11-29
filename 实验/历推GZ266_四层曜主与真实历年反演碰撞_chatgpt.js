function experiment(){
 const mod=(a,b)=>((a%b)+b)%b;
 const months=Array.from({length:6},(_,m)=>mod(2+30*m,7));
 const day=mod(148+36+163-1,7),year=mod(148+36+1-1,7);
 const night=Array.from({length:24},(_,h)=>mod(day+5*h,7));
 let map=new Map(),witness=null,A=0;
 for(let y=0;y<28;y++){let start=A;for(let n=0;n<365+(y%4===3?1:0);n++,A++){if(n>=360)continue;let key=[A%60,A%7,(start+30*Math.floor(n/30))%7,start%7].join(",");let v=map.get(key);if(v){if(!witness)witness={key,first:v.first,second:{y,n,A}};v.count++}else map.set(key,{count:1,first:{y,n,A}})}}
 const hist={};for(let v of map.values())hist[v.count]=(hist[v.count]||0)+1;
 const ideal=new Set();for(let a=0;a<2520;a++)ideal.add([a%60,a%7,2*Math.floor(a/30)%7,3*Math.floor(a/360)%7].join(","));
 const result={months,day,year,night,dayFirst:night[12],sourceAlternativeLeap37:mod(148+37+163-1,7),regularDates:28*360,fullCivilDays:A,keys:map.size,hist,witness,idealKeys:ideal.size,calendarAlignedJointPeriodDays:20*A};
 if(months.join(",")!=="2,4,6,1,3,5"||day!==3||year!==2||night[12]!==0||map.size!==9120||hist[2]!==960||ideal.size!==2520)throw Error("regression");
 return result;
}
console.log(JSON.stringify(experiment(),null,2));
