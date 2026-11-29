function experiment(){
 const mod=(x,n)=>((x%n)+n)%n;
 const T=60272,models={};
 for(const [name,N] of [["year",165],["solarMonth",1980],["synodicMonth",2041]]){
  let increments={},phase=[0,0,0,0,0,0,0],matchStep=0;
  for(let i=0;i<N;i++){
   let a=Math.floor(i*T/N),b=Math.floor((i+1)*T/N);
   increments[b-a]=(increments[b-a]||0)+1;phase[mod(a-3*i,7)]++;
   if(mod(b-a,7)===3)matchStep++;
  }
  models[name]={N,increments,phase,matchFixedPhase0:phase[0],bestFixedOffsetMatches:Math.max(...phase),matchStep,endActual:T%7,endFixed:mod(3*N,7)};
 }
 let pairs=new Map(),triples=new Set(),each=new Map();
 for(let a=0;a<420;a++){let k=[a%60,a%7].join(",");pairs.set(k,a%28);triples.add([k,a%28].join(","));let p=[a%60,a%7].join(",");if(!each.has(p))each.set(p,new Set());each.get(p).add(a%28);}
 for(let [k,h] of pairs){let [d,w]=k.split(",").map(Number);if(h!==d%4+4*mod(2*(w-d%4),7))throw Error("CRT");}
 const result={T,models,alternativePingreeTotal:60265,alternativeTotalWeekday:60265%7,cycle60_28:triples.size,day60weekday7:pairs.size,maxMansionAmbiguity:Math.max(...[...each.values()].map(x=>x.size)),fixedYearSequence:Array.from({length:7},(_,i)=>3*i%7)};
 if(models.year.matchStep!==0||models.year.endActual===models.year.endFixed||models.solarMonth.matchStep!==872||models.synodicMonth.matchStep!==0||pairs.size!==420||triples.size!==420)throw Error("regression");
 return result;
}
console.log(JSON.stringify(experiment(),null,2));
